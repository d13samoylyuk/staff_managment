# The Web Application for Staff Mangagment

> Written on Python using Django.

## Terminology
**App** — Web Application 



## DataBase Administration
To manage the Database itself, meaning the Staff information, an Administrative Account is required to be create per each managing person. The Administrative Account is created by admin profile. To log in to the Administrative Account, follow the "Administration" link located at the top of the Web Application.


## Daily Use

### Shift Lider
Shift Leader uses the App to:
1. Log their Team attendance;
2. View the team of the shift for current date and for the month;
3. Veiw attendance statistics;
4. Log reports.
> the list is not complete.


### ~Office Workers~
~Office Workers~ use the App at least to:
1. Gather Shift Leaders' logged attendance info;
2. Manage Staff Database via Administrative Account;
3. Veiw attendance statistics;
4. View reports.
> the list is not complete.


### Admin
Full access to the Database and its configurations.


## Limitations per Users Level
<...>


## Project Tasks
> The numeral order of the tasks does not define their priority.

1. Add models:
    - "Position";
    - "Shift";
    - "Department";
    - "Attendance";
    - "Report";
    - "ShiftLeader"

2. Create a non-administrative loging and users managment.
    - The user profiles must be linked to the Database.

3. Create attendance loggin algorithm.
    - For Shift Leaders.

4. Create a scoring system.
    - Each Unit has their Profile.
    - Each Profile has fields (or should reflect):
        - English level;
        - Bio (free-text);
        - Position(s) level.

5. Define access levels per position.