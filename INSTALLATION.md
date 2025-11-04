=========================
INSTALLATION & SETUP
=========================

Follow these steps to get the project and its dependencies set up on your local machine.

1. Clone the Repository:
   git clone https://github.com/AadiBolics/vision-bot.git

2. Navigate to the Project Directory:
   cd vision-bot

3. Create and Activate a Virtual Environment:
   This will create a self-contained Python environment for the project.

   python -m venv venv
   .\venv\Scripts\activate

4. Install Required Dependencies:
   This command reads the requirements.txt file and installs all the necessary libraries.

   pip install -r requirements.txt

=========================
USAGE
=========================

Once installed, you can run the bot by following these steps:

1. Open the Game:
   Launch the Chrome browser and navigate to the following address:
   
   chrome://dino

2. Run the Bot:
   Ensure your virtual environment is still active and you are in the vision-bot directory. Run the main script from your terminal:

   python main.py

3. Start the Game:
   - The script will print a 3-second countdown in your terminal.
   - Immediately click on the game window to give it focus.
   - Press the Spacebar once to start the game. The bot will take over all controls.

4. Stop the Bot:
   To stop the script, return to your terminal window and press Ctrl+C.