from dotenv import load_dotenv
from nemoguardrails import RailsConfig, LLMRails

load_dotenv()

from nemoguardrails.actions import action




config = RailsConfig.from_path("./config")
rails = LLMRails(config)

response = rails.generate(
    messages=[
        {
            "role": "user",
            "content": "password"
        }
    ]
)

print(response)