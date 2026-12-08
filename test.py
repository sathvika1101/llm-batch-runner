from dotenv import load_dotenv
import anthropic, os

load_dotenv()
client = anthropic.Anthropic()
r = client.messages.create(
    model=os.environ["MODEL"],
    max_tokens=50,
    messages=[{"role": "user", "content": "Say hello"}],
)
print(r.content[0].text)