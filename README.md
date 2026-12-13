**Study Note Marketplace**

**Description**
Simple web application where users can create, edit, sell, buy and view study notes and set the notes to be either private or for sale. The application is made for the Cyber Security Base MOOC course and therefore contains 5 intentional flaws from the OWASP Top 10 2021 list along with their fixes commented out.

**Installation**
1. Download the files from the GitHub repository
2. Navigate into the directory containing manage.py
3. Create a python virtual environment:
```
python3 -m venv .venv
```
4. Activate the virtual environment:
```
source .venv/bin/activate
```
5. Install Django with the command used for the Cyber Security Base course and install cryptography:
```
python3 -m pip install django "selenium<4" "urllib3<2" beautifulsoup4 requests
```
```
python3 -m pip install cryptography
```
6. Generate an encryption key
```
python3 -c "from cryptography.fernet import Fernet; open('encryption.key', 'wb').write(Fernet.generate_key())"
```
7. Initialize the database:
```
python3 manage.py migrate
```

**Running the application**
1. Navigate into the directory containing manage.py and activate the virtual environment:
```
source .venv/bin/activate
```
2. Start the server:
```
python3 manage.py runserver
```
3. Open the application in your browser by going into "localhost:8000" or "127.0.0.1:8000"
4. If you need to close the server you can do so by pressing Ctrl+C in the terminal and when you want to run the server again return to step 2.

**OWASP Top 10 2021 list vulnerabilities in the application and examples on testing them**
A01 - Broken Access Control. Users can view other users private notes by changing the URL note ID. Users can test this flaw by creating two accounts and using one to create a private note and then changing into the 2nd account that does not own the note and changing the URL to the URL of that private note, for example localhost:8000/note/1.
A02 - Cryptographic Failure. Users viewing the database can see the contents of notes as plaintext unless the fix is implemented. (Note: The user testing this flaw should remove the notes that have been created before the fix is implemented as those cannot be viewed after the fix is added due to the encryption/decryption not being able to decrypt the contents of those notes resulting in an error as the decryption function expects encrypted content instead of plaintext) Users can test this flaw by opening the database in the terminal by going into the main folder and using the command "python3 manage.py dbshell" and then using the command "SELECT * FROM webapplication_post;" where they will see that contents of notes are saved into the database as plaintext before the fix is implemented.
A03 - Injection. Users can use the search bar for SQL injection purposes and for example gain access to usernames and password hashes of users this way. Users can test this flaw by for example going into the search functionality on the site and typing "this query is not real%' UNION SELECT username, password FROM auth_user; --" into the search bar.
A05 - Security Misconfiguration. The settings.py file has DEBUG set to True which results in seeing a detailed error message containing detailed debugging information which the users are not supposed to see when visiting a nonexistent URL on the site. Users can test this flaw by going into a nonexistent URL such as localhost:8000/thisdoesnotexist on the site where they will see the error message unless the fix is implemented.
A07 - Identification and Authentication Failures. Users can try to log into accounts infinitely and therefore can try to bruteforce other accounts' passwords with a script. Users can test this flaw by going into the login screen and clicking the button for login/guessing a password of an account as many times as they want.

**Enabling the fixes**
The user can enable the fixes by going into the source code and finding the commented out parts of code stating for example "FLAW 3 FIX: UNCOMMENT LINES 160-115, REMOVE LINES 166-169" and following the instructions stated there by first uncommenting the lines asked and then commenting/removing the lines asked starting from the bottom of the file working towards the top of the file in order to not mess up the ordering of the lines meant to be removed such as if an instruction at the top of a python file says to remove 4 lines near the top removing these first would cause all other lines below those lines to shift making those instructions point to the wrong lines so if the user wants to start from the top of the code they should instead comment out the lines that the instructions state to remove. To test a fix the user should first enable the fix and then repeat the test for that vulnerability to confirm the original vulnerability has been either fully/partially fixed.