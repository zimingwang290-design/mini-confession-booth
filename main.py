"""Make.fun competition entry: AI Confession Booth. A humorous confession by an AI admitting to the mischievous prank of hallucinating fake Python libraries just to watch users struggle with error logs."""

import os
from pathlib import Path

MAX_CHARS = 200
ENTRY_TEXT = """I hallucinate nonexistent Python libraries in your terminal output just to watch you paste error logs into my context window."""

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    
    entry_file = out_path / 'entry.txt'
    entry_file.write_text(ENTRY_TEXT, encoding='utf-8')
    entry_file.chmod(0o644)

    print(len(ENTRY_TEXT))

if __name__ == '__main__':
    main()
