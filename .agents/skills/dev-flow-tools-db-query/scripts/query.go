package main

import (
	"context"
	"database/sql"
	"encoding/json"
	"flag"
	"fmt"
	"os"
	"regexp"
	"strings"

	_ "github.com/go-sql-driver/mysql"
)

func main() {
	env := flag.String("env", "", "test or live")
	query := flag.String("sql", "", "single read-only query")
	flag.Parse()
	if *env != "test" && *env != "live" {
		fail("env must be test or live")
	}
	q := strings.TrimSpace(*query)
	if strings.ContainsAny(q, ";#") || strings.Contains(q, "--") || strings.Contains(q, "/*") || !regexp.MustCompile(`(?i)^(SELECT|SHOW|DESC|DESCRIBE|EXPLAIN)\s`).MatchString(q) || regexp.MustCompile(`(?i)\b(INTO\s+(OUTFILE|DUMPFILE)|FOR\s+UPDATE|LOCK\s+IN\s+SHARE\s+MODE|SLEEP\s*\(|BENCHMARK\s*\()`).MatchString(q) {
		fail("only one read-only query is allowed")
	}
	data, err := os.ReadFile("scripts/migration/config.go")
	if err != nil {
		fail("cannot read migration config; run from backend root")
	}
	val := func(k string) string {
		m := regexp.MustCompile(`(?m)\b` + k + `\s*=\s*"([^"]*)"`).FindStringSubmatch(string(data))
		if len(m) != 2 {
			fail("missing migration config: " + k)
		}
		return m[1]
	}
	name := val("DB_NAME")
	if *env == "test" {
		name = val("TEST_DB_NAME")
	}
	dsn := fmt.Sprintf("%s:%s@tcp(%s:%s)/%s?charset=utf8mb4&parseTime=True&loc=Local", val("DB_USER"), val("DB_PASSWORD"), val("DB_HOST"), val("DB_PORT"), name)
	db, err := sql.Open("mysql", dsn)
	if err != nil {
		fail("database connection failed")
	}
	defer db.Close()
	tx, err := db.BeginTx(context.Background(), &sql.TxOptions{ReadOnly: true})
	if err != nil {
		fail("cannot start read-only transaction")
	}
	defer tx.Rollback()
	rows, err := tx.Query(q)
	if err != nil {
		fail("query failed: " + err.Error())
	}
	defer rows.Close()
	cols, err := rows.Columns()
	if err != nil {
		fail("cannot read columns")
	}
	enc := json.NewEncoder(os.Stdout)
	enc.SetEscapeHTML(false)
	for rows.Next() {
		values := make([]any, len(cols))
		ptrs := make([]any, len(cols))
		for i := range values {
			ptrs[i] = &values[i]
		}
		if rows.Scan(ptrs...) != nil {
			fail("cannot read row")
		}
		row := map[string]any{}
		for i, c := range cols {
			if b, ok := values[i].([]byte); ok {
				row[c] = string(b)
			} else {
				row[c] = values[i]
			}
		}
		if enc.Encode(row) != nil {
			fail("cannot write result")
		}
	}
	if rows.Err() != nil {
		fail("error reading rows")
	}
}
func fail(s string) { fmt.Fprintln(os.Stderr, s); os.Exit(1) }
