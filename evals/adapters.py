#!/usr/bin/env python3
"""统一大模型调用适配器（纯 Python 标准库，零外部依赖）。

支持多种裁判与待测 Runner 通道：
- agy: Antigravity CLI（本机免配 Key，支持 --model 切换多厂商模型）
- claude: Claude Code CLI（支持 claude / claude-unified / claude-mm）
- codex: Codex CLI（codex exec）
- openai: 任意 OpenAI 兼容 HTTP API（OpenAI / OpenRouter / Kimi / MiniMax / DeepSeek / Ollama）
- anthropic: Anthropic Messages API
- mock: 离线测试用确定性桩
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
from typing import Any, Dict, Optional
import urllib.error
import urllib.request


class AdapterError(RuntimeError):
    """适配器调用失败。"""


class TimeoutAdapterError(AdapterError):
    """适配器调用超时（属于运行预算/基础设施超时，非研报内容硬伤）。"""


def infer_model_family(backend: str, model: Optional[str] = None) -> str:
    """推断模型家族，用于检测待测模型与裁判模型是否存在同源偏见风险。"""
    b = (backend or "").lower().strip()
    m = (model or "").lower().strip()
    if b == "mock":
        return "mock"
    if "gemini" in m or "google" in m:
        return "gemini"
    if "claude" in m or "opus" in m or "sonnet" in m or "haiku" in m:
        return "claude"
    if "minimax" in m or b == "claude-mm":
        return "minimax"
    if "gpt" in m or "o1" in m or "o3" in m or "o4" in m or "codex" in m or b == "codex":
        return "openai"
    if "deepseek" in m:
        return "deepseek"
    if "kimi" in m or "moonshot" in m:
        return "kimi"
    if "qwen" in m:
        return "qwen"
    if b == "anthropic" or b == "claude":
        return "claude"
    if b == "openai":
        return "openai"
    if b == "agy":
        return "gemini"
    return "unknown"


def _unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise AdapterError("裁判 JSON 包含重复字段")
        obj[key] = value
    return obj


def extract_json_object(text: str) -> Dict[str, Any]:
    """从模型自由文本输出中稳健提取第一个 JSON 对象。"""
    s = text.strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```\s*$", "", s)
    try:
        obj = json.loads(s, object_pairs_hook=_unique_keys)
        if isinstance(obj, dict):
            return obj
    except json.JSONDecodeError:
        pass

    start = s.find("{")
    while start != -1:
        depth = 0
        in_str = False
        esc = False
        for i in range(start, len(s)):
            ch = s[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            else:
                if ch == '"':
                    in_str = True
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        candidate = s[start:i + 1]
                        try:
                            obj = json.loads(candidate, object_pairs_hook=_unique_keys)
                            if isinstance(obj, dict):
                                return obj
                        except json.JSONDecodeError:
                            break
        start = s.find("{", start + 1)
    raise AdapterError(f"无法从模型输出解析合法 JSON 对象，前 240 字：{text[:240]!r}")


def call_llm(
    prompt: str,
    backend: str = "agy",
    model: Optional[str] = None,
    system_prompt: Optional[str] = None,
    timeout: int = 180,
    cwd: Optional[Path] = None,
    allow_tools: bool = False,
    effort: str = "medium",
    cli_bin: Optional[str] = None,
    expect_json: bool = False,
) -> Dict[str, Any]:
    """统一执行一次模型调用，返回 {text, duration_s, usage, cost_usd, raw}。"""
    t0 = time.monotonic()
    full_prompt = f"{system_prompt.strip()}\n\n{prompt}" if system_prompt else prompt

    if backend == "mock":
        return _call_mock(full_prompt, expect_json=expect_json)
    if backend == "agy":
        return _call_agy(full_prompt, model=model, timeout=timeout, cwd=cwd, allow_tools=allow_tools, effort=effort, cli_bin=cli_bin)
    if backend in ("claude", "claude-mm", "claude-unified"):
        default_bin = cli_bin or ("claude-mm" if backend == "claude-mm" else ("claude-unified" if backend == "claude-unified" else "claude"))
        return _call_claude(full_prompt, model=model, timeout=timeout, cwd=cwd, allow_tools=allow_tools, cli_bin=default_bin)
    if backend == "codex":
        return _call_codex(full_prompt, model=model, timeout=timeout, cwd=cwd, allow_tools=allow_tools, cli_bin=cli_bin or "codex")
    if backend == "openai":
        return _call_openai_http(prompt, system_prompt=system_prompt, model=model, timeout=timeout, expect_json=expect_json)
    if backend == "anthropic":
        return _call_anthropic_http(prompt, system_prompt=system_prompt, model=model, timeout=timeout)
    raise AdapterError(f"不支持的 backend：{backend}（可选：agy / claude / claude-mm / codex / openai / anthropic / mock）")


def _call_mock(prompt: str, expect_json: bool = False) -> Dict[str, Any]:
    if expect_json:
        if "## 报告甲" in prompt and "## 报告乙" in prompt:
            return {"text": '{"winner":"平局","margin":"无","reason":"mock"}'}
        prompt = prompt.split("## 待评测报告全文", 1)[0]
        ids = re.findall(r'"id":\s*"([RS]-[A-Z0-9]+)"', prompt)
        results = {}
        for rid in ids:
            if rid.startswith("S-"):
                results[rid] = {"score": 3, "quote": "", "reason": "mock 基准分"}
            else:
                results[rid] = {"status": "PASS", "quote": "", "reason": "mock 通过"}
        return {"text": json.dumps({"items": results}, ensure_ascii=False), "duration_s": 0.01, "usage": {}, "cost_usd": 0.0}
    return {"text": "# Mock 报告\n\n基准日期：2026-12-06\n数据来源：公司年报。\n", "duration_s": 0.01, "usage": {}, "cost_usd": 0.0}


def _call_agy(
    prompt: str,
    model: Optional[str],
    timeout: int,
    cwd: Optional[Path],
    allow_tools: bool,
    effort: str,
    cli_bin: Optional[str],
) -> Dict[str, Any]:
    exe = cli_bin or "agy"
    cmd = [exe, "--output-format", "json", "--print-timeout", f"{timeout}s"]
    if allow_tools:
        cmd.append("--dangerously-skip-permissions")
    else:
        cmd.append("--disable-slash-commands")
        prompt = "【执行模式：纯文本直出，禁止调用任何文件/终端/联网工具，直接按要求输出最终回答。】\n\n" + prompt
    if model:
        cmd.extend(["--model", model])
    elif effort:
        cmd.extend(["--effort", effort])
    # 当 prompt 较长（>60KB）时避免命令行参数长度限制，写临时文件引导或截断保护
    tmp_prompt_file: Optional[Path] = None
    if len(prompt.encode("utf-8")) > 90_000:
        fd, tmp_name = tempfile.mkstemp(prefix="agy_prompt_", suffix=".txt")
        os.close(fd)
        tmp_prompt_file = Path(tmp_name)
        tmp_prompt_file.write_text(prompt, encoding="utf-8")
        cmd.append(f"-p=请先读取 {tmp_prompt_file} 的完整提示词并严格按其中要求作答。")
    else:
        cmd.append(f"-p={prompt}")

    t0 = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout + 30,
        )
    except subprocess.TimeoutExpired as exc:
        raise TimeoutAdapterError(f"agy 调用超时（{timeout}s）") from exc
    finally:
        if tmp_prompt_file and tmp_prompt_file.exists():
            tmp_prompt_file.unlink()

    duration = time.monotonic() - t0
    if proc.returncode != 0:
        err_tail = (proc.stderr or proc.stdout)[-400:]
        if proc.returncode == 3 or "DEADLINE_EXCEEDED" in err_tail or "print timeout" in err_tail:
            raise TimeoutAdapterError(f"agy 调用超时（{timeout}s）：{err_tail[:220]}")
        raise AdapterError(f"agy 返回码 {proc.returncode}：{err_tail}")

    data = _parse_last_json_line(proc.stdout)
    if data.get("status") not in (None, "SUCCESS"):
        raise AdapterError(f"agy 状态异常：{data}")
    return {
        "text": str(data.get("response", "")),
        "duration_s": round(float(data.get("duration_seconds", duration)), 2),
        "usage": data.get("usage") or {},
        "cost_usd": None,
        "raw": data,
    }


def _call_claude(
    prompt: str,
    model: Optional[str],
    timeout: int,
    cwd: Optional[Path],
    allow_tools: bool,
    cli_bin: str,
) -> Dict[str, Any]:
    cmd = [cli_bin, "-p", "--output-format", "json", "--no-session-persistence"]
    if model:
        cmd.extend(["--model", model])
    if allow_tools:
        cmd.append("--dangerously-skip-permissions")
    else:
        cmd.extend(["--tools", "", "--max-turns", "1"])

    t0 = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            input=prompt,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        raise TimeoutAdapterError(f"{cli_bin} 调用超时（{timeout}s）") from exc

    duration = time.monotonic() - t0
    if proc.returncode != 0:
        raise AdapterError(f"{cli_bin} 返回码 {proc.returncode}：{(proc.stderr or proc.stdout)[-400:]}")

    data = _parse_last_json_line(proc.stdout)
    if data.get("is_error"):
        raise AdapterError(f"{cli_bin} 返回错误：{data.get('result')}")
    return {
        "text": str(data.get("result", "")),
        "duration_s": round(float(data.get("duration_ms", duration * 1000)) / 1000.0, 2),
        "usage": data.get("usage") or {},
        "cost_usd": data.get("total_cost_usd"),
        "raw": data,
    }


def _call_codex(
    prompt: str,
    model: Optional[str],
    timeout: int,
    cwd: Optional[Path],
    allow_tools: bool,
    cli_bin: str,
) -> Dict[str, Any]:
    fd, out_name = tempfile.mkstemp(prefix="codex_eval_", suffix=".txt")
    os.close(fd)
    out_path = Path(out_name)
    cmd = [
        cli_bin, "exec",
        "--skip-git-repo-check",
        "--ephemeral",
        "-s", "workspace-write" if allow_tools else "read-only",
        "-o", str(out_path),
    ]
    if model:
        cmd.extend(["-m", model])
    if cwd:
        cmd.extend(["-C", str(cwd)])
    cmd.append("-")

    t0 = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout,
        )
        duration = time.monotonic() - t0
        out_text = out_path.read_text(encoding="utf-8") if out_path.exists() else ""
    except subprocess.TimeoutExpired as exc:
        raise TimeoutAdapterError(f"codex exec 超时（{timeout}s）") from exc
    finally:
        if out_path.exists():
            out_path.unlink()

    if proc.returncode != 0 or not out_text.strip():
        raise AdapterError(f"codex exec 失败（rc={proc.returncode}）：{(proc.stderr or proc.stdout)[-400:]}")
    return {
        "text": out_text,
        "duration_s": round(duration, 2),
        "usage": {},
        "cost_usd": None,
        "raw": {},
    }


def _call_openai_http(
    prompt: str,
    system_prompt: Optional[str],
    model: Optional[str],
    timeout: int,
    expect_json: bool,
) -> Dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise AdapterError("未设置 OPENAI_API_KEY 或 OPENROUTER_API_KEY")
    base_url = os.environ.get("OPENAI_BASE_URL") or (
        "https://openrouter.ai/api/v1" if os.environ.get("OPENROUTER_API_KEY") and not os.environ.get("OPENAI_API_KEY")
        else "https://api.openai.com/v1"
    )
    use_model = model or os.environ.get("EVAL_JUDGE_MODEL") or "anthropic/claude-sonnet-4.5"
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    payload: Dict[str, Any] = {"model": use_model, "messages": messages, "temperature": 0}
    if expect_json:
        payload["response_format"] = {"type": "json_object"}

    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")[:400]
        raise AdapterError(f"OpenAI 兼容接口 HTTP {exc.code}：{err_body}") from exc
    duration = time.monotonic() - t0
    content = body["choices"][0]["message"]["content"]
    return {
        "text": content,
        "duration_s": round(duration, 2),
        "usage": body.get("usage") or {},
        "cost_usd": None,
        "raw": body,
    }


def _call_anthropic_http(
    prompt: str,
    system_prompt: Optional[str],
    model: Optional[str],
    timeout: int,
) -> Dict[str, Any]:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise AdapterError("未设置 ANTHROPIC_API_KEY")
    base_url = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com")
    use_model = model or os.environ.get("EVAL_JUDGE_MODEL") or "claude-sonnet-4-5"
    payload: Dict[str, Any] = {
        "model": use_model,
        "max_tokens": 4096,
        "temperature": 0,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system_prompt:
        payload["system"] = system_prompt
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/v1/messages",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")[:400]
        raise AdapterError(f"Anthropic 接口 HTTP {exc.code}：{err_body}") from exc
    duration = time.monotonic() - t0
    blocks = [b.get("text", "") for b in body.get("content", []) if isinstance(b, dict) and b.get("type") == "text"]
    return {
        "text": "\n".join(blocks),
        "duration_s": round(duration, 2),
        "usage": body.get("usage") or {},
        "cost_usd": None,
        "raw": body,
    }


def _parse_last_json_line(stdout: str) -> Dict[str, Any]:
    for line in reversed(stdout.splitlines()):
        s = line.strip()
        if s.startswith("{") and s.endswith("}"):
            try:
                obj = json.loads(s, object_pairs_hook=_unique_keys)
                if isinstance(obj, dict):
                    return obj
            except json.JSONDecodeError:
                continue
    return extract_json_object(stdout)
