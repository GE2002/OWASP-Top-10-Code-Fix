### 1. Broken Access Control ###

The original code looked up a profile using the ID from the URL without checking
who it belonged to. That could let someone see another user's information.
I fixed it by checking that the person is signed in and that the requested ID matches
their own ID. I also return only the username because that's the only field this example needs.

### 2. Broken Access Control ###

The original code usesd the ID from the URL to look up an account and return its information. It didn't check who was signed in or weather the account belongs to them. I added a sign in check and compared the requested ID to the signed in user's ID before looking up the account. I also limited
the respond to the account ID so the route doesn't send the whole user record.

### 3. Cryptographic Failures ###

The original code used MD5 without a salt, so password guesses were fast to check and matching 
passwords had the same hash. I switched to Argon2id using Spring Security Crypto and Bouncy
Castle. It makes each guess more expensive and gives each password hash a fresh salt.

### 4. Cryptographic Failures ###

The original code used SHA-1 without a salt, so password guesses were fast to check and matching passwords had the same hash. I switched to Argon2id because it makes each guess more expensive and gives each password hash a fresh salt.

### 5. Injection ###

The original code put the username directly into the SQL query, so the input could change what the 
database does and expose records. I used a PreparedStatment with a ? and passed the username separately with setString(). That keeps the username a value and keeps the query structure fixed.

### 6. Injection ###

The original code trusted the username from the request, so unexpected input could change
which user the database matched. I check that the username is one string in the allowed 
format, then use it in an exact match query. I also return only the username to keep the 
rest of the user record private.

### 7. Insecure Design ###

The original code lets someone reset account just by knowing its email address. I changed it so the app sends a reset token to the verified email. The token expires after 15 minutes and can only be used once. The app also stores an Argon2id hash of the new password.

### 8. Software and Data Integrity Failures ###

The original page ran the script from teh CDN without checking wheather it had changed. I used a 
specific version and added an integeity hash. if the CDN sends different code, the browser blocks it.

### 9. Server-Side Request Forgery ###

The original code would fetch any URL someone entered, which could let the program reach a priavte service. I changed it so users choose from approved sites, and I turned off redirects so the request stays with the chosen destination.

### 10. Identification and Authentication Failures ###

The original code compared the password directly, which suggests it was stored in a readable from.
I changed it to check the entered password against a saved Argon2id hash using matches(). That
lets the app verify the password without storing the original.


###OWASP References
- #1 and #2 - [Broken Access Control](https://top10.owasp.org/2021/A01_2021-Broken_Access_Control/)
- #3 and #4 - [Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- #5 — [SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- #6 — [Injection](https://top10.owasp.org/2021/A03_2021-Injection/)
- #7 — [Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)
- #8 — [Third-Party JavaScript Management](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_JavaScript_Management_Cheat_Sheet.html)
- #9 — [Server-Side Request Forgery](https://top10.owasp.org/2021/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/)
- #10 - [Identification and Authentication Failures](https://top10.owasp.org/2021/A07_2021-Identification_and_Authentication_Failures/)