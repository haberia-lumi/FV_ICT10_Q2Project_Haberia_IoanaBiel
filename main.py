from pyscript import display, document
# Grade Calculator Code
def create_profile(e):  
  # getting name value
  first = (document.getElementById("firstname").value)
  second = (document.getElementById("lastname").value)

  # name
  profile = f"Name: {first} {second}" 
  
  # list and tuple for subject and unit
  subjects = ["Science","Math", "English", "Filipino", "ICT", "PE"]
  unitsubject = (5, 3, 2, 1)

  # getting grades
  sci = float(document.getElementById('science').value)
  ma = float(document.getElementById('math').value)
  eng = float(document.getElementById('english').value)
  fil = float(document.getElementById('filipino').value)
  ic = float(document.getElementById('ict').value)
  pe = float(document.getElementById('pe').value)

  # grade summary
  subjects = f'''{subjects[0]}: {sci:.0f}\n
{subjects[1]}: {ma:.0f}\n
{subjects[2]}: {eng:.0f}\n
{subjects[3]}: {fil:.0f}\n
{subjects[4]}: {ic:.0f}\n
{subjects[5]}: {pe:.0f}\n
 ''' 
  #setting limit 
  if sci > 100 or eng > 100 or ma > 100 or fil > 100 or ic > 100 or pe > 100:
    document.getElementById("grades").innerText = "❌ Error: Grades must not be greater than 100"
    document.getElementById("studentprofile").innerText = profile
    document.getElementById("gwaa").innerText = "❌ Error"
    document.getElementById('form').reset()

  #formula  
  else: 
    sum = (sci * 5 + ma * 5 + eng * 5 + fil * 3 + ic * 2 + pe * 1)
    units = (5 * 3) + 3 + 2 + 1
    gwa = sum / units

    gwavalue = f'Your general weighted average is {gwa:.2f}'
    

    #displaying name, grade summary, and gwa
    document.getElementById("grades").innerText = subjects
    document.getElementById("studentprofile").innerText = profile
    document.getElementById("gwaa").innerText = gwavalue
    document.getElementById('form').reset()

# Club Info Code
from pyscript import display, document


# Dictionary containing all club information
# Dictionaries inside a dictionary
clubs = {
    "none": {"message": "Please choose a club"},
    "marching_band": {
        "name": "Marching Band",
        "description": "A performance-based club focused on musical discipline and teamwork.",
        "meeting_time": "Tuesday and Wednesday, 03:00 – 04:30 PM",
        "location": "Band Room",
        "moderator": "Mr. Emilio Alumno",
        "members": 45
    },
    "glee_club": {
        "name": "Glee Club",
        "description": "A vocal ensemble that performs choral and contemporary music.",
        "meeting_time": "Monday, 03:00 – 05:00 PM",
        "location": "High School Music Room",
        "moderator": "Mr. Denver Martin",
        "members": 30
    },
    "dance_club": {
        "name": "Dance Club",
        "description": "A club that develops dance skills and stage confidence.",
        "meeting_time": "Tuesday, 03:00 – 05:00 PM",
        "location": "Teatro Preciosa",
        "moderator": "Mr. Alfred Cases",
        "members": 35
    },
    "math_club": {
        "name": "Math Club",
        "description": "Enhances problem-solving and analytical thinking skills.",
        "meeting_time": "Monday, 02:30 – 03:00 PM",
        "location": "Room 404",
        "moderator": "Mr. Nicole Gabuya",
        "members": 25
    },
    "science_club": {
        "name": "Science Club",
        "description": "Encourages curiosity and hands-on scientific exploration.",
        "meeting_time": "Tuesday, 03:00 – 04:00 PM",
        "location": "Room 404",
        "moderator": "Ms. Jameelyn Maramag",
        "members": 28
    },
    "communications_arts": {
        "name": "Communications Arts Club",
        "description": "Focuses on media, journalism, and effective communication skills.",
        "meeting_time": "Wednesday & Friday, 03:00 – 04:00 PM",
        "location": "Room 406",
        "moderator": "Ms. Yannis Fernandez",
        "members": 22
    },
    "cocc": {
        "name": "COCC (Cadet Officer Candidate Course)",
        "description": "Leadership training program for discipline and service.",
        "meeting_time": "Wednesday, 02:30 – 04:30 PM",
        "location": "Quadrangle / Teatro Preciosa",
        "moderator": "SSgt. Jemima David PA (Res)",
        "members": 40
    },
    "social_science": {
        "name": "Social Science Club",
        "description": "Explores society, culture, and civic responsibility.",
        "meeting_time": "Tuesday, 03:00 – 04:00 PM",
        "location": "Room 409",
        "moderator": "Mr. Roberto Lim",
        "members": 20
    },
    "volleyball": {
        "name": "Volleyball Varsity",
        "description": "Competitive team focused on athletic excellence and teamwork.",
        "meeting_time": "Wednesday, 03:00 – 04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 18
    },
    "basketball": {
        "name": "Basketball Varsity",
        "description": "Develops competitive basketball skills and sportsmanship.",
        "meeting_time": "Monday, 03:00 – 04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 20
    }
}


def create_clubprofile(e):
    # Get selected club from dropdown
    selected_club = document.getElementById("club").value

    # Select output element
    output = document.getElementById("clubprofile")

    if selected_club == "none":
        output.innerHTML = f"<strong>{clubs['none']['message']}</strong>"
    else:
        club = clubs[selected_club]
        output.innerHTML = f"""
        <strong>{club['name']}</strong><br><br>
        <strong>Description:</strong> {club['description']}<br>
        <strong>Meeting Time:</strong> {club['meeting_time']}<br>
        <strong>Location:</strong> {club['location']}<br>
        <strong>Club Moderator:</strong> {club['moderator']}<br>
        <strong>Number of Members:</strong> {club['members']}
        """

