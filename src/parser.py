import requests
from bs4 import BeautifulSoup


class ForumParser:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
        }

    def parse_page(self, url: str = None, html_content: str = None):
       
        if url:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            html_content = response.text

        if not html_content:
            return []

        soup = BeautifulSoup(html_content, "lxml")
        parsed_data = []



        posts = soup.find_all("div", class_="post")
        for post in posts:
            # Извлекаем ID из атрибута id="post-123"
            post_id_str = post.get("id", "").replace("post-", "")
            if not post_id_str.isdigit():
                continue
            post_id = int(post_id_str)

            author_tag = post.find("span", class_="author")
            author = author_tag.text.strip() if author_tag else "Unknown"

            message_tag = post.find("div", class_="message")
            message = str(message_tag.decode_contents()).strip() if message_tag else ""

            parsed_data.append({
                "id": post_id,
                "name": author,
                "message": message
            })

        return parsed_data

    def save_to_db(self, parsed_data: list, repository):
        for item in parsed_data:
            try:
                if repository.get_by_id(item["id"]) is None:
                    repository.add(item["id"], item["name"], item["message"])
                else:
                    repository.update(item["id"], item["message"])
            except Exception as e:
                print(f"Ошибка при сохранении ID {item['id']}: {e}")
        return True