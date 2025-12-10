import argparse
import re
import os


def validate_email(email: str) -> bool:
    """Проверяет валидность почты"""
    pattern = r"^[A-Za-z0-9._%+-]{1,64}@(gmail\.com|mail\.ru|yandex\.ru)$"
    return bool(re.fullmatch(pattern, email))


def validate_surname(surname: str) -> bool:
    """Проверяет валидность фамилии"""
    if not surname:
        return False
    return bool(re.fullmatch(r"^[A-ZА-ЯЁ][a-zа-яё]*$", surname))


def parse_profile(text: str) -> tuple[str, str]:
    """Разделяет файл по строкам и возвращает валидную пару (фамилия,почта)"""
    lines = [line.strip() for line in text.strip().split("\n") if line.strip()]
    if len(lines) < 6:
        return None

    if not lines[0].startswith("Фамилия:"):
        return None
    try:
        surname = lines[0].split(":", 1)[1].strip()
    except IndexError:
        raise IndexError("error: index not found or not exist")

    if not validate_surname(surname):
        return None

    contact_line = lines[4]
    if not contact_line.startswith("Номер телефона или email:"):
        return None
    try:
        contact = contact_line.split(":", 1)[1].strip()
    except IndexError:
        raise IndexError("error: index not found or not exist")

    if validate_email(contact):
        return (surname, contact)
    return None


def openning(file: str) -> str:
    """Считывает файл и сохраняет"""
    try:
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
            return content
    except FileNotFoundError:
        raise FileNotFoundError(f"error: file '{file}' not found.")


def extract_emails(filename: str) -> list[tuple[str, str]]:
    """Разделяет файл и сохраняет результат"""
    content = openning(filename)
    questionnaires = re.split(r"\n\s*\d+\)\s*", content)
    results = []
    for q in questionnaires:
        if q.strip():
            parsed = parse_profile(q)
            if parsed:
                results.append(parsed)
    return results


def save_emails(emails: list[str], output_filename: str) -> None:
    """Сохраняет адреса в новый файл"""
    try:
        with open(output_filename, "w", encoding="utf-8") as f:
            for surname, email in emails:
                f.write(f"{surname}: {email}\n")

    except Exception as e:
        raise Exception(f"Error saving the file: {e}")


def create_parser() -> tuple[str, str]:
    parser = argparse.ArgumentParser(description="Извлечение корректных email ")
    parser.add_argument("filename", type=str, help="Путь к файлу")
    parser.add_argument(
        "-o", "--output", type=str, default="emails.txt", help="Имя выходного файла"
    )
    args = parser.parse_args()
    return (args.filename, args.output)


def main() -> None:
    filename, output = create_parser()

    if not os.path.exists:
        print(f"error: file '{filename}' not found.")
        return

    valid_emails = extract_emails(filename)

    if not valid_emails:
        print("No valid email addresses were found.")
        return

    for i, (surname, email) in enumerate(valid_emails, 1):
        print(f"  {i}. {surname}: {email}")

    save_emails(valid_emails, output)


if __name__ == "__main__":
    main()
