# README: Get buku_kemendikbud.json

This project provides a dataset of Kemendikbud (Ministry of Education and Culture, Indonesia) textbooks in JSON format, as found in `buku_kemendikbud.json`.

## Source
The data in `buku_kemendikbud.json` is retrieved from the following API endpoint:

```
https://api.buku.cloudapp.web.id/api/catalogue/getPenggerakTextBooks?limit=2000&type_pdf&order_by=updated_at
```

- The API returns a list of textbooks (buku sekolah penggerak) in JSON format.
- The `limit=2000` parameter ensures up to 2000 records are fetched.
- The `type_pdf` parameter filters for PDF books.
- The `order_by=updated_at` parameter sorts the results by the last update time.

## How to Download the Data
You can download the data using `curl` or `wget`:

### Using curl
```sh
curl -o buku_kemendikbud.json "https://api.buku.cloudapp.web.id/api/catalogue/getPenggerakTextBooks?limit=2000&type_pdf&order_by=updated_at"
```

### Using wget
```sh
wget -O buku_kemendikbud.json "https://api.buku.cloudapp.web.id/api/catalogue/getPenggerakTextBooks?limit=2000&type_pdf&order_by=updated_at"
```

## File Description
- `buku_kemendikbud.json`: Contains the list of textbooks with metadata such as title, author, class, subject, ISBN, and download links for the PDF files.

## Example Entry
```json
{
  "id": "2843",
  "title": "Pendidikan Pancasila untuk SMA/MA/SMK/MAK Kelas XI",
  "attachment": "https://static.buku.kemdikbud.go.id/content/pdf/bukuteks/kurikulum21/Pendidikan-Pancasila-BS-KLS-XI-Rev.pdf",
  "class": "11",
  "level": "SMA/MA/SMK/MAK",
  "writer": "Sri Cahyati, Siti Nurjanah, Ali Usman",
  ...
}
```

## License
The data is provided by Kemendikbud and is intended for educational and research purposes.
7. Properly handles URL-encoded filenames
8. Supports large file downloads with streaming
9. UTF-8 support for Indonesian characters

**Note:** The script will preserve the original filename from the URL. If you want to customize filenames (e.g., using book title + class), you can modify the `filename` variable accordingly.