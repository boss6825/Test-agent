"""Configuration constants for the LeetCode Contest Auto-Solver."""

import os
from dotenv import load_dotenv

load_dotenv()

# LeetCode URLs
LEETCODE_BASE_URL = "https://leetcode.com"
CONTEST_URL_TEMPLATE = "https://leetcode.com/contest/{contest_slug}/"
PROBLEM_URL_TEMPLATE = "https://leetcode.com/problems/{slug}/"

#LLM api keys
OPENAI_API_KEY="your_api_key_here"
