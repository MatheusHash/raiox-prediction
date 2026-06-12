from utils.image_utils import load_image, show_image
from preprocessing.image_preprocessing import preprocess_image

def main():
    path = "data/raw/normal_xray.png"

    print("📥 Carregando imagem...")
    image = load_image(path)

    print("⚙️ Aplicando preprocessamento...")
    processed = preprocess_image(image)

    print("🖼 Exibindo resultado...")
    show_image("Original", image)
    show_image("Processada", processed)

    print("✅ Pipeline inicial funcionando!")

if __name__ == "__main__":
    main()