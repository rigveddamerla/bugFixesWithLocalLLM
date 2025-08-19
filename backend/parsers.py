def parse_logs(raw_logs: str) -> str:
    """
    Naive parser: just return last 10 lines.
    Later: detect language/runtime (Python, Java, Node.js).
    """
    lines = raw_logs.strip().split("\n")
    return "\n".join(lines[-10:])
