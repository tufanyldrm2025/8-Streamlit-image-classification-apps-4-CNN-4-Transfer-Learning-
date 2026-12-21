
# HuggingFace Spaces yükleme (8 uygulama)

Her klasör ayrı bir Space'tir. Klasörlerin adı ve gereken model dosyası:

| Klasör | Model dosyası |
|---|---|
| fruitveg_cnn / fruitveg_transfer | fruitveg_custom.keras / fruitveg_transfer.keras |
| rice_cnn / rice_transfer | rice_custom.keras / rice_transfer.keras |
| datefruit_cnn / datefruit_transfer | datefruit_custom.keras / datefruit_transfer.keras |
| grapevine_cnn / grapevine_transfer | grapevine_custom.keras / grapevine_transfer.keras |

Her Space için:
1. https://huggingface.co/new-space → SDK: **Streamlit**, Space adı: klasör adı.
2. Klasördeki `app.py`, `requirements.txt`, `README.md` dosyalarını ve ilgili `.keras` modelini yükle (Files → Add file → Upload files).
3. Space build olunca (birkaç dakika) uygulama açılır. Linki rapora ve README'ye ekle.

Notlar: README.md'nin üstündeki `---` bloğu HuggingFace'in ayar bloğudur, silme. 10 MB'tan büyük modeller yüklemede otomatik Git LFS ile saklanır.
