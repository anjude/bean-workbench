package cmd

import (
	"fmt"
	"path/filepath"
	"strings"

	"github.com/spf13/cobra"
)

var videoCmd = &cobra.Command{
	Use:   "video",
	Short: "管理公开视频文件",
}

func init() {
	downloadCmd := &cobra.Command{
		Use:   "download <公开视频链接>",
		Short: "下载 yt-dlp 可访问的公开视频",
		Args:  cobra.ExactArgs(1),
		RunE: func(cmd *cobra.Command, args []string) error {
			cmd.SilenceUsage = true
			outputDir, _ := cmd.Flags().GetString("output-dir")
			if strings.TrimSpace(outputDir) == "" {
				return fmt.Errorf("请用 --output-dir 指定视频保存目录")
			}
			absolute, err := filepath.Abs(outputDir)
			if err != nil {
				return err
			}
			return runCollectorCommand(cmd, []string{"download-video", args[0], "--output-dir", absolute})
		},
	}
	downloadCmd.Flags().String("output-dir", "", "视频保存目录")
	videoCmd.AddCommand(downloadCmd)
	rootCmd.AddCommand(videoCmd)
}
