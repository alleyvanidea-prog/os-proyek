import argparse
import csv
import subprocess
import time
import os
import sys

PROMPT = "Jelaskan dengan singkat apa itu sistem operasi."

def ukur(model, container):
    perintah = [
        "docker", "exec", container,
        "ollama", "run", model, PROMPT
    ]

    mulai = time.perf_counter()

    hasil = subprocess.run(
        perintah,
        capture_output=True,
        text=True,
        timeout=300
    )

    durasi = time.perf_counter() - mulai

    if hasil.returncode != 0:
        print("Gagal menjalankan Ollama:")
        print(hasil.stderr)
        return None

    print("\nJawaban model:")
    print(hasil.stdout.strip())

    return round(durasi, 2)


def main():
    parser = argparse.ArgumentParser(
        description="Pengukur waktu model Ollama"
    )

    parser.add_argument("--label", required=True)
    parser.add_argument("--model", default="qwen2.5:0.5b")
    parser.add_argument("--container", default="so-ollama")
    parser.add_argument("--ulang", type=int, default=3)
    parser.add_argument("--keluaran", default="hasil_ollama.csv")

    args = parser.parse_args()

    if args.ulang < 1:
        sys.exit("Jumlah ulangan minimal 1.")

    file_baru = not os.path.exists(args.keluaran)

    with open(args.keluaran, "a", newline="") as file:
        kolom = ["label", "ulangan", "model", "durasi_detik"]
        penulis = csv.DictWriter(file, fieldnames=kolom)

        if file_baru:
            penulis.writeheader()

        for nomor in range(1, args.ulang + 1):
            print(f"\nPengukuran {nomor}/{args.ulang}")

            try:
                durasi = ukur(args.model, args.container)
            except subprocess.TimeoutExpired:
                print("Pengukuran melewati batas 300 detik.")
                continue

            if durasi is not None:
                penulis.writerow({
                    "label": args.label,
                    "ulangan": nomor,
                    "model": args.model,
                    "durasi_detik": durasi
                })
                file.flush()
                print(f"Waktu eksekusi: {durasi} detik")

    print("\nPengukuran selesai.")


if __name__ == "__main__":
    main()
