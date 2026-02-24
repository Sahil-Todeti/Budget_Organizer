# Smart Budget Organizer (Python CLI)

A simple AI-inspired command-line app to help users plan savings and spend more responsibly.

## Features

- Welcomes users with:
  - `Hey, welcome to your budget friendly app made with AI`
- Prompts users to link one account:
  - `Gmail`, `X`, `Yahoo`, or `AppleID`
- Collects:
  - personal annual income
  - total family annual income
  - savings timeline (months)
  - total savings goal
- Offers two smart paths:
  - `Save more for the future` (monthly target + action plan)
  - `Spend on travel or another purchase` (budget-aware travel/purchase suggestions)

## Project Structure

```text
.
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
└── tests
    └── test_app.py
```

## Requirements

- Python 3.9+

## Setup

```bash
cd /Users/sahiltodeti/Documents/New\ project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the App

```bash
python3 app.py
```

## Run Tests

```bash
python3 -m unittest discover -s tests -q
```

## Example Flow

1. Choose account to link (`Gmail`, `X`, `Yahoo`, `AppleID`)
2. Enter income and family income
3. Enter saving timeline and target
4. Choose:
   - save for future, or
   - spend on travel/purchase
5. Receive recommendations

## Notes

- This project currently uses rule-based recommendations (no external APIs).
- You can extend it with data storage, a web UI, and real travel/deal integrations.
