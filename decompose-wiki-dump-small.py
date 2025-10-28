import bz2
import re
import os

def extract_selected_pages(dump_path, output_dir, target_titles):
    print("⏳ Sayfa içerikleri çıkarılıyor...")

    os.makedirs(output_dir, exist_ok=True)

    found = 0
    buffer_title = None
    buffer_text = ""

    with bz2.open(dump_path, "rt", encoding="utf-8", errors="ignore") as f:
        for line in f:
            # Başlık tespiti
            if "<title>" in line:
                # Bir önceki sayfayı kaydet
                if buffer_title in target_titles and buffer_text.strip():
                    file_path = os.path.join(output_dir, target_titles[buffer_title])
                    with open(file_path, "w", encoding="utf-8") as out:
                        out.write(buffer_text.strip())
                    print(f"✅ Kaydedildi: {buffer_title}")
                    found += 1

                    if found == len(target_titles):
                        break

                # Yeni başlık
                buffer_title = (
                    line.replace("<title>", "")
                        .replace("</title>", "")
                        .strip()
                )
                buffer_text = ""

            # İçerik toplama
            if "<text" in line:
                buffer_text = re.sub(r"<.*?>", "", line)
            elif buffer_text:
                buffer_text += line.replace("</text>", "")

    print("\n📌 Tamamlandı!")
    print(f"📂 Çıktılar burada: {output_dir}")


if __name__ == "__main__":
    dump_file = "trwiki-latest-pages-articles.xml.bz2"
    output_dir = "extracted_pages"

    # 🔥 Hedef sayfaların dump’da başarılı bulunan versiyonları
    targets = {
        "Cengiz Han": "Cengiz_Han.json",
        "Türkiye": "Turkiye.json",
        "Osmanlı İmparatorluğu": "Osmanli_Imparatorlugu.json",
        "İstanbul": "Istanbul.json",
        "İstanbul'un Fethi": "Istanbulun_Fethi.json",
    }

    extract_selected_pages(dump_file, output_dir, targets)
