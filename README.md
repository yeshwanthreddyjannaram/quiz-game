# Quiz Game

A command-line **Quiz Game** built using **Python** that allows users to answer multiple-choice questions, calculate scores, and track their highest score using JSON file storage.

## Features

- Multiple-choice quiz questions
- Random question selection
- Score calculation
- User-friendly command-line interface
- Stores questions using JSON
- Saves highest score permanently
- Displays final score after the quiz
- Input validation

## Technologies Used

- Python 3
- JSON
- File Handling
- Random Module

## Project Structure

```
quiz_game/
│
├── quiz_game.py
├── questions.json
├── highscore.json
├── README.md
```

## How to Run

1. Clone the repository:

```bash
git clone <your-repository-link>
```

2. Open the project folder:

```bash
cd quiz_game
```

3. Run the program:

```bash
python quiz_game.py
```

## How It Works

- Quiz questions are loaded from `questions.json`.
- The program randomly selects questions.
- User answers are checked automatically.
- The final score is displayed at the end.
- If the user achieves a new high score, it is saved in `highscore.json`.

## Future Improvements

- Add more question categories
- Add difficulty levels
- Add timer for each question
- Add graphical user interface (GUI)
- Add leaderboard system

## Author

**Yeshwanth Reddy Jannaram**