# llm-batch-runner
# llm-batch-runner

## What it does
Reads product deals from `deals.csv`, asks a Claude model to write a deal
description of 40 words or fewer for each one, and saves the results to
`outputs.csv` with word count, token usage and latency for every row.
If one row fails, the error is saved and the run continues.

## Setup
1. Clone the repo and open the folder.
2. Create and activate a virtual environment:
   python -m venv .venv
   .venv\Scripts\activate
3. Install the packages:
   python -m pip install anthropic python-dotenv
4. Create a `.env` file in the project folder with:
   ANTHROPIC_API_KEY=your-key-here
   MODEL=your-model-name-here
   `.env` is listed in `.gitignore`, so it is never committed.
## Run
python batch_runner.py
python stats.py
`batch_runner.py` creates `outputs.csv`. `stats.py` prints total tokens,
average latency, estimated cost and how many outputs went over 40 words.

## What I noticed in the outputs
Most outputs stated the correct new price and discount. Two outputs (rows 16 and 19) broke the 40-word limit, because the model refused to write a description when data was missing (row 16) or when there was no discount (row 19). It did not invent a discount for row 16. Row 20 repeated the CSV's 20% instead of the real 30%, so the model does not check the maths. The model also added claims that weren't in the data, such as "limited-time" (rows 3, 14, 17) and "while this deal lasts" (rows 8, 9, 12, 14, 20).
