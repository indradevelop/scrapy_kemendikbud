import json
import os
import requests
from urllib.parse import unquote

def download_pdf(pdf_url, file_path):
    """Download a PDF file from a URL and save it to the specified path"""
    try:
        response = requests.get(pdf_url, stream=True)
        response.raise_for_status()
        
        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        file_size = os.path.getsize(file_path) / 1024
        print(f"✓ Downloaded ({file_size:.2f} KB) → {file_path}")
        return True
    except Exception as e:
        print(f"✗ Download failed: {str(e)}")
        return False

def safe_get(value, default="unknown"):
    """Safely get and convert a value, handling None"""
    if value is None:
        return default
    return str(value).replace("_", " ").upper()

def process_book(book):
    """Process a single book dictionary"""
    if "attachment" not in book or book["attachment"] is None:
        print(f"Skipping book (no attachment found): {book.get('title', 'Untitled')}")
        return
    
    pdf_url = book["attachment"]
    
    # Safely get and convert subject and book_type
    subject = safe_get(book.get("subject"))
    book_type = safe_get(book.get("book_type"))
    title = book.get("title", "Untitled Book")
    
    # Create folder structure
    base_dir = os.path.join(subject, book_type)
    os.makedirs(base_dir, exist_ok=True)
    
    # Extract filename from URL
    filename = unquote(pdf_url.split("/")[-1])
    file_path = os.path.join(base_dir, filename)
    
    print(f"\nProcessing: {title}")
    print(f"- Subject: {subject}")
    print(f"- Type: {book_type}")
    print(f"- URL: {pdf_url}")
    
    # Download if file doesn't exist
    if os.path.exists(file_path):
        print(f"✓ File already exists: {file_path}")
    else:
        download_pdf(pdf_url, file_path)

# Load JSON data from file
try:
    with open('buku_kemendikbud.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Check if we have the expected structure
    if "results" in data and isinstance(data["results"], list):
        books = data["results"]
        print(f"Found {len(books)} books in 'results' array")
        
        for book in books:
            process_book(book)
    else:
        print("Unexpected JSON structure. 'results' array not found.")
        print("Top-level keys found:", list(data.keys()))

except FileNotFoundError:
    print("Error: buku_kemendikbud.json file not found")
except json.JSONDecodeError:
    print("Error: Invalid JSON format in buku_kemendikbud.json")
except Exception as e:
    print(f"Error loading JSON file: {str(e)}")

print("\nProcessing complete!")