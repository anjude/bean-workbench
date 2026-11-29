"""持仓文件校验与私有 JSON 写入。"""

import json
import os
import tempfile
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


class InputError(ValueError):
    pass


def number(value, name, optional=False, positive=False):
    if value is None and optional:
        return None
    if value is None or isinstance(value, bool):
        raise InputError(name + " 必须为明确的有限数字")
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise InputError(name + " 不是有效数字")
    if not result.is_finite() or result < 0 or (positive and result <= 0):
        raise InputError(name + " 必须为有限非负数" + ("且大于零" if positive else ""))
    return result


def instant(value, name):
    try:
        result = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        raise InputError(name + " 必须为 ISO 时间")
    if result.utcoffset() is None:
        raise InputError(name + " 必须包含时区")
    return result


def text_required(value, name):
    if not isinstance(value, str) or not value.strip():
        raise InputError(name + " 必须为非空文本")
    return value


def load(path):
    with Path(path).open(encoding="utf-8") as stream:
        return json.load(stream)


def validate_position(p):
    for key in ("id", "symbol", "asset", "side"):
        text_required(p.get(key), "position." + key)
    q = number(p.get("quantity"), "quantity", positive=True)
    if p["asset"] == "stock":
        if p["side"] != "long":
            raise InputError("MVP 正股仅支持 long")
        number(p.get("average_cost"), "average_cost", optional=True)
    elif p["asset"] == "option":
        if p["side"] != "short" or p.get("right") not in ("P", "C"):
            raise InputError("MVP 期权仅支持 short P/C")
        if q != q.to_integral_value():
            raise InputError("期权张数必须为整数")
        number(p.get("strike"), "strike", positive=True)
        number(p.get("multiplier"), "multiplier", positive=True)
        try:
            date.fromisoformat(p["expiry"])
        except (KeyError, ValueError, TypeError):
            raise InputError("expiry 必须为 YYYY-MM-DD")
        number(p.get("entry_premium"), "entry_premium", optional=True)
        number(p.get("opening_fees"), "opening_fees", optional=True)
    else:
        raise InputError("asset 仅支持 stock/option")


def portfolio_positions(data):
    if "holdings" not in data:
        return data["positions"]
    if "positions" in data or not isinstance(data["holdings"], dict):
        raise InputError("holdings must be an object and replace positions")
    positions = []
    for symbol, holding in data["holdings"].items():
        if not isinstance(holding, dict) or not isinstance(holding.get("options"), list):
            raise InputError("invalid holding: " + symbol)
        price = holding.get("underlying_price")
        if price is not None:
            number(price["value"], "underlying_price.value", positive=True)
            instant(price["observed_at"], "underlying_price.observed_at")
            text_required(price["source"], "underlying_price.source")
            if price.get("as_of") is not None:
                instant(price["as_of"], "underlying_price.as_of")
        cache = holding.get("iv_cache", {})
        if not isinstance(cache, dict):
            raise InputError("iv_cache 必须为对象")
        for contract, entry in cache.items():
            expiry, right, strike = contract.split("|")
            date.fromisoformat(expiry)
            strike_value = number(strike, "iv_cache.strike", positive=True)
            if right not in ("P", "C") or strike != format(strike_value.normalize(), "f"):
                raise InputError("iv_cache 合约键格式无效")
            if not isinstance(entry, dict) or type(entry.get("iv")) not in (int, float):
                raise InputError("iv_cache.iv 必须为数字")
            number(entry["iv"], "iv_cache.iv", positive=True)
            instant(entry.get("as_of"), "iv_cache.as_of")
            text_required(entry.get("source"), "iv_cache.source")
        stock = holding.get("stock")
        for position, asset in [(stock, "stock")] + [(p, "option") for p in holding["options"]]:
            if asset == "stock" and position is None:
                continue
            if not isinstance(position, dict) or position.get("symbol") != symbol or position.get("asset") != asset:
                raise InputError("holding symbol or asset mismatch: " + symbol)
            positions.append(position)
    return positions


def validate_portfolio(data):
    if data.get("schema_version") != 1 or data.get("currency") != "USD":
        raise InputError("MVP 需要 schema_version=1、currency=USD")
    instant(data.get("as_of"), "portfolio.as_of")
    text_required(data.get("source"), "portfolio.source")
    if "holdings" not in data and not isinstance(data.get("positions"), list):
        raise InputError("positions 必须为列表")
    ids = set()
    for p in portfolio_positions(data):
        validate_position(p)
        if p["id"] in ids:
            raise InputError("重复仓位 ID: " + p["id"])
        ids.add(p["id"])
    account = data.get("account", {})
    number(account.get("cash_for_assignment"), "cash_for_assignment", optional=True)
    return data


def write_private(path, content):
    path = Path(path)
    if not path.parent.exists():
        path.parent.mkdir(parents=True, mode=0o700)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=str(path.parent), delete=False) as stream:
        temporary = Path(stream.name)
        os.chmod(str(temporary), 0o600)
        stream.write(content)
    temporary.replace(path)
    os.chmod(str(path), 0o600)
