from pathlib import Path

SENTENCE = "$50,200 on Friday: shorts above $48,700 squeezed by spot accumulation."

def main():
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        file_path = output_dir / "entry.txt"
        file_path.write_text(SENTENCE, encoding="utf-8")
    except OSError:
        file_path = Path("entry.txt")
        file_path.write_text(SENTENCE, encoding="utf-8")

if __name__ == "__main__":
    main()
