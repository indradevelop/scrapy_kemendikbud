import json

# Load data from JSON file
with open('buku_kemendikbud.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Filter by subjects and get titles (case-insensitive)
def filter_titles_by_subjects(json_data, subjects):
    subject_set = set(s.lower() for s in subjects)
    return '\n'.join(
        item['title'] for item in json_data.get('results', [])
        if (item.get('subject', '') or '').lower() in subject_set
    )

# Example usage
# subject_filter = 'agama_budha'
# subject_filter = 'agama_hindu'
# subject_filter = 'agama_islam'
# subject_filter = 'agama_katolik'
# subject_filter = 'agama_khonghucu'
# subject_filter = 'agama_kristen'
# subject_filter = 'agriteknologi_pengolahan_hasil_pertanian'
# subject_filter = 'Antropologi'
# subject_filter = 'bahasa_Indonesia'
# subject_filters = ['bahasa_Indonesia', 'bahasa indonesia', 'indonesia']
# subject_filters = ['Bahasa_Inggris', 'Bahasa Inggris', 'Bahasa-inggris']
# subject_filters = ['biologi']
# subject_filters = ['desain_komunikasi_visual']
# subject_filters = ['ekonomi']
# subject_filters = ['fisika']
# subject_filters = ['geografi']
subject_filters = ['informatika']
titles = filter_titles_by_subjects(data, subject_filters)
print(titles)
