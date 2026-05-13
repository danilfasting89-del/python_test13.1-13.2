import codecs
import re

def delete_html_tags(html_file, result_file='cleaned.txt'):

    tag_pattern = re.compile(r'<[^>]+>')

    with codecs.open(html_file, 'r', 'utf-8') as f_in:
        html_content = f_in.read()

    text_with_tags_removed = tag_pattern.sub('', html_content)

    lines = text_with_tags_removed.splitlines()

    non_empty_lines = [line.strip() for line in lines if line.strip()]

    cleaned_text = '\n'.join(non_empty_lines)

    with codecs.open(result_file, 'w', 'utf-8') as f_out:
        f_out.write(cleaned_text)

    print(f"Файл успішно очищено. Результат збережено у '{result_file}'")