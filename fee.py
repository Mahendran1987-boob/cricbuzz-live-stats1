import streamlit as st
import requests
import pandas as pd
import altair as alt
import plotly.express as px
import mysql.connector

# Custom background color using CSS
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-color: #D6EAF8; /* Light blue */
}

[data-testid="stHeader"] {
    background-color: rgba(0,0,0,0); /* Transparent header */
}

[data-testid="stSidebar"] {
    background-color: #FADBD8; /* Light pink sidebar */
}
</style>
"""
menu = ["Home Page","Live Match Page", "Top Player Stats Page", "SQL Queries & Analytics Page","CRUD Operations Page"]
choice = st.sidebar.selectbox("Select Action", menu)

st.markdown(page_bg, unsafe_allow_html=True)
st.title("CRIC BUZZ LiveStats Real-Time Cricket Insights SQL-Based Analytics")
# Main content based on sidebar selection
if choice == "Home":
    st.title("Home Page")
    st.write("Welcome to the home page!")
elif choice == "Live Match Page":
    st.title("Live Match Page")
    
    url = "https://free-cricbuzz-cricket-api.p.rapidapi.com/cricket-livescores"

    headers = {
	"x-rapidapi-key": "369ff7e5bbmsha24c9a34114b9a9p194695jsndf5ddc6cac96",
	"x-rapidapi-host": "free-cricbuzz-cricket-api.p.rapidapi.com"
}

    response = requests.get(url, headers=headers)

    print(response.json())
    #st.write(response.json())
    data = response.json()
    st.write(data)
    #data(filter)
    #st.write(data.keys())
    #st.write(dict.keys(typeMatches))
    type_matches = data['typeMatches']
    #st.write(type_matches[0])

    series_matches = type_matches[0]['seriesMatches']
    #st.write('series_matches[0]')

    series_wrapper = series_matches[0]['seriesAdWrapper']
    #st.write(series_wrapper.keys())


    matches_list = series_wrapper['matches']
    first_match = matches_list[0]
    #st.write(first_match['matchInfo'])
    #st.write(data['typeMatches'])

    match_info = first_match['matchInfo']
    #st.write("Match Id", match_info['matchId'])
    st.write("Series Name", match_info['seriesName'])
    st.write("Match Description", match_info['matchDesc'])
    st.write("Match Format", match_info['matchFormat'])
    st.write("Match Start Date", match_info['startDate'])

    st.write("Team 1 :", match_info['team1']['teamName'])
    st.write("Team 2 :", match_info['team2']['teamName'])
    st.write("Venue", match_info['venueInfo']['ground'])
    import requests

    url1 = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

    headers1 = {
	"x-rapidapi-key": "c4c4088097mshbdbd6be3a2ecb9ep1a38b4jsnc85a576e4fa1",
	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
    }
    response1 = requests.get(url, headers=headers)
    data1 = response1.json()
    st.write(data1['typeMatches'][0]['seriesMatches'][0]['seriesAdWrapper']['matches'][0]['matchInfo']['venueInfo'])
    st.write(data1['typeMatches'][0]['seriesMatches'][0]['seriesAdWrapper']['matches'][0]['matchInfo']['team1'])
    st.write(data1['typeMatches'][0]['seriesMatches'][0]['seriesAdWrapper']['matches'][0]['matchInfo']['team2'])
    st.write(data1['typeMatches'][0]['seriesMatches'][0]['seriesAdWrapper']['matches'][0]['matchScore']['team1Score']['inngs1'])  
    st.write(data1['typeMatches'][0]['seriesMatches'][0]['seriesAdWrapper']['matches'][0]['matchScore']['team2Score']['inngs1']) 


elif choice == "Top Player Stats Page":
    st.title("Top Player Stats Page")

    import mysql.connector
    import pandas as pd

        # --- MySQL Connection ---
    conn = mysql.connector.connect(
            host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
            user="4WVDZuAtFtoRPZC.root",
            password="VXKozLiQluzZ7a9c",
            database="cricbuzz",
            port=4000
        )

        # --- Query for top 10 players by Runs ---
    query = """
        SELECT *
        FROM testplayersrecords
        ;
        """
        # --- Fetch data into DataFrame ---
    df = pd.read_sql(query, conn)
    st.write(df)
    conn.close()


    url = "https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/40381/scard"

    headers = {
	"x-rapidapi-key": "c4c4088097mshbdbd6be3a2ecb9ep1a38b4jsnc85a576e4fa1",
	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
    }

    r2 = requests.get(url, headers=headers)
    for i in r2.json()['scorecard'][0]['batsman']:
        st.write(i['name'],i['runs'],i['balls'])

    for i in r2.json()['scorecard'][1]['batsman']:
        st.write(i['name'],i['runs'],i['balls'])

    st.write("Top Player Stats Page")

elif choice == "SQL Queries & Analytics Page":
    st.title("Cricket Data Queries")
    # List of questions
    questions = [
    "Question 1: Find all players who represent India.",
    "Question 2: Show all cricket matches played in the last few days.",
    "Question 3: List the top 10 highest run scorers in ODI cricket.",
    "Question 4: Display all cricket venues with capacity > 50,000.",
    "Question 5: Calculate how many matches each team has won.",
    "Question 6: Count how many players belong to each playing role.",
    "Question 7: Find the highest individual batting score in each format.",
    "Question 8: Show all cricket series that started in 2024.",
    "Question 9: Find all-rounders with >1000 runs & >50 wickets.",
    "Question 10: Last 20 completed matches (desc, teams, winner, venue).",
    "Question 11: Compare players across formats (runs, averages).",
    "Question 12: Analyze team performance home vs away.",
    "Question 13: Batting partnerships with 100+ runs.",
    "Question 14: Bowling performance at different venues.",
    "Question 15: Players in close matches (<50 runs OR <5 wickets).",
    "Question 16: Players' batting performance trends since 2020.",
    "Question 17: Does winning the toss give an advantage?",
    "Question 18: Most economical bowlers (ODI & T20, min 10 matches).",
    "Question 19: Consistent batsmen (avg runs + std deviation).",
    "Question 20: Matches played & batting averages across formats.",
    "Question 21: Player performance ranking system (bat, bowl, field).",
    "Question 22: Head-to-head match analysis between teams.",
    "Question 23: Recent player form & momentum (last 10 innings).",
    "Question 24: Best batting partnerships (avg, 50+ runs, highest).",
    "Question 25: Time-series analysis of player performance evolution."
    ]

    # Sidebar selection
    selected_question = st.sidebar.selectbox("Select a Question", questions)

    # Display the selected question
    st.subheader("You selected:")
    st.write(selected_question)

    # Logic for each question
    if selected_question.startswith("Question 1"):
        st.write("")
        # Your SQL / API call here

    elif selected_question.startswith("Question 2"):
        st.write("Displaying recent cricket matches: Match description, teams, venue, city, date (most recent first).")
        # Your SQL / API call here

    elif selected_question.startswith("Question 3"):
        st.write("Displaying top 10 highest ODI run scorers: Name, total runs, average")
        import mysql.connector
        import pandas as pd

        # --- MySQL Connection ---
        conn = mysql.connector.connect(
            host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
            user="4WVDZuAtFtoRPZC.root",
            password="VXKozLiQluzZ7a9c",
            database="cricbuzz",
            port=4000
        )

        # --- Query for top 10 players by Runs ---
        query = """
        SELECT Player_ID, Name, Matches, Innings, Runs, Average
        FROM testplayersrecords
        ORDER BY Runs DESC
        LIMIT 10;
        """

        # --- Fetch data into DataFrame ---
        df = pd.read_sql(query, conn)

        print(df)
        st.write(df)

        conn.close()

        # Your SQL / API call here

    elif selected_question.startswith("Question 4"):
        st.write("Displaying cricket venues with capacity > 50,000: Venue name, city, country, capacity.")
        # Your SQL / API call here

    elif selected_question.startswith("Question 5"):
        st.write("Displaying number of matches won by each team: Team name and total wins (highest first).")
        # Your SQL / API call here

    elif selected_question.startswith("Question 6"):
        st.write("Counting players per playing role: Role and count of players.")
        # Your SQL / API call here

    elif selected_question.startswith("Question 7"):
        st.write("Displaying highest individual batting score per format: Format and highest score.")
        # Your SQL / API call here

    elif selected_question.startswith("Question 8"):
        st.write("Displaying cricket series started in 2024: Series name, host country, match type, start date, total matches.")
        # Your SQL / API call here

    elif selected_question.startswith("Question 9"):
        st.write("Displaying all-rounders with >1000 runs and >50 wickets: Name, runs, wickets, format.")
    # SQL/API code here

    elif selected_question.startswith("Question 10"):
        st.write("Displaying last 20 completed matches: Description, teams, winner, margin, venue.")
        # SQL/API code here

    elif selected_question.startswith("Question 11"):
        st.write("Comparing players across formats: Runs in Test, ODI, T20I, and overall batting average.")
        # SQL/API code here

    elif selected_question.startswith("Question 12"):
        st.write("Analyzing team performance home vs away: Wins count for each condition.")
        # SQL/API code here

    elif selected_question.startswith("Question 13"):
        st.write("Batting partnerships with combined 100+ runs: Player names, runs, innings.")
        # SQL/API code here

    elif selected_question.startswith("Question 14"):
        st.write("Bowling performance at venues: Avg economy, wickets, matches played (min 3 matches, min 4 overs per match).")
        # SQL/API code here

    elif selected_question.startswith("Question 15"):
        st.write("Players performing well in close matches (<50 runs OR <5 wickets): Avg runs, total close matches, wins when batting.")
        # SQL/API code here

    elif selected_question.startswith("Question 16"):
        st.write("Batting performance over years (since 2020): Avg runs/match, avg strike rate (min 5 matches per year).")
        # SQL/API code here
    elif selected_question.startswith("Question 17"):
        st.write("Investigating toss impact: % of matches won by toss winners (bat/bowl).")
    # SQL/API logic here

    elif selected_question.startswith("Question 18"):
        st.write("Most economical bowlers (ODI & T20): Economy rate + wickets (min 10 matches, 2 overs/match).")
    # SQL/API logic here

    elif selected_question.startswith("Question 19"):
        st.write("Most consistent batsmen: Avg runs + std deviation (since 2022, 10+ balls/innings).")
    # SQL/API logic here

    elif selected_question.startswith("Question 20"):
        st.write("Matches played & batting averages in Test/ODI/T20 (min 20 matches).")
    # SQL/API logic here

    elif selected_question.startswith("Question 21"):
        st.write("Player ranking: Weighted score combining batting, bowling, fielding.")
    # SQL/API logic here

    elif selected_question.startswith("Question 22"):
        st.write("Head-to-head team analysis (last 3 years, min 5 matches).")
    # SQL/API logic here

    elif selected_question.startswith("Question 23"):
        st.write("Recent form analysis: Avg runs (last 5 vs 10), strike rate trend, 50+ scores, consistency.")
    # SQL/API logic here

    elif selected_question.startswith("Question 24"):
        st.write("Successful batting partnerships: Avg runs, 50+ count, highest score, success rate.")
    # SQL/API logic here

    elif selected_question.startswith("Question 25"):
        st.write("Time-series player evolution: Quarterly runs/strike rate, trends, career phase.")
    # SQL/API logic here
    st.write(" ")
elif choice == "CRUD Operations Page":
    # --- MySQL Connection ---
    def get_connection():
        return mysql.connector.connect(
            host='gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
            user='4WVDZuAtFtoRPZC.root',
            password='VXKozLiQluzZ7a9c',
            port = 4000,
            database ='cricbuzz'                                              
        )
    
    def create_player(player_id, name, matches, innings, runs, average):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO players (player_id, player_name, matches, innings, runs, average) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (player_id, name, matches, innings, runs, average))
        conn.commit()
        conn.close()

# --- CRUD Functions ---
    def fetch_player(player_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM players WHERE player_id = %s", (player_id,))
        row = cursor.fetchone()
        conn.close()
        return row

    def update_player(player_id, name, matches, innings, runs, average):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE players 
        SET player_name=%s, matches=%s, innings=%s, runs=%s, average=%s
        WHERE player_id=%s
        """, (name, matches, innings, runs, average, player_id))
        conn.commit()
        conn.close()

    def delete_player(player_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM players WHERE player_id = %s", (player_id,))
        conn.commit()
        conn.close()

# --- Streamlit UI ---
    menu = ["Create", "Read", "Update", "Delete"]
    choice = st.sidebar.selectbox("Select Action", menu)

# --- CREATE ---
    if choice == "Create":
        st.subheader("Add New Player")

        player_id = st.text_input("Player ID")
        name = st.text_input("Player Name")
        matches = st.text_input("Matches")
        innings = st.text_input("Innings")
        runs = st.text_input("Runs")
        average = st.text_input("Average")

        if st.button("Create Player"):
           if player_id and name:
              create_player(player_id, name, matches, innings, runs, average)
              st.success(f"Player {name} added successfully!")
        else:
            st.error("Player ID and Name are required.")

# --- READ ---
    elif choice == "Read":
        st.subheader("Fetch Player Information")

        player_id = st.text_input("Enter Player ID to Fetch")
        if st.button("Fetch Data"):
            data = fetch_player(player_id)
            if data:
                # Display player info with labels and textboxes (readonly)
                st.text_input("Player ID", value=str(data["player_id"]), disabled=True)
                st.text_input("Player Name", value=data["player_name"], disabled=True)
                st.text_input("Matches", value=str(data["matches"]), disabled=True)
                st.text_input("Innings", value=str(data["innings"]), disabled=True)
                st.text_input("Runs", value=str(data["runs"]), disabled=True)
                st.text_input("Average", value=str(data["average"]), disabled=True)
            else:
                st.warning("No player found with that ID")

# --- UPDATE ---
    elif choice == "Update":
        st.subheader("Update Player Information")

        player_id = st.text_input("Enter Player ID to Update")
        if st.button("Fetch Data"):
            data = fetch_player(player_id)
            if data:
                    name = st.text_input("Player Name", value=data["player_name"])
                    matches = st.text_input("Matches", value=str(data["matches"]))
                    innings = st.text_input("Innings", value=str(data["innings"]))
                    runs = st.text_input("Runs", value=str(data["runs"]))
                    average = st.text_input("Average", value=str(data["average"]))

                    if st.button("Update Player"):
                        update_player(player_id, name, matches, innings, runs, average)
                        st.success("Player information updated successfully!")

                    #submit_update = st.form_submit_button("Update Player")
                    #if submit_update:
                    #   update_player(name,matches, innings, runs, average)
                    #    st.success("Player information updated successfully!")
            else:
                st.warning("⚠️ No player found with that ID")


# --- DELETE ---
    elif choice == "Delete":
        st.subheader("Delete Player")

        player_id = st.text_input("Enter Player ID to Delete")
        if st.button("Delete Player"):
            if player_id:
                delete_player(player_id)
                st.success(f"Player with ID {player_id} deleted successfully!")
            else:
                st.error("Please enter a Player ID")



#mahendran = mysql.connector.connect(host='gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
#                              user='4WVDZuAtFtoRPZC.root',
#                               password='VXKozLiQluzZ7a9c',
#                               port = 4000,
#                               database ='cricbuzz')
#karthik = mahendran.cursor()
#karthik.execute("""select * from players""")
#data = karthik.fetchall()
#st.write(data)             
url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/trending"

headers = {
	"x-rapidapi-key": "369ff7e5bbmsha24c9a34114b9a9p194695jsndf5ddc6cac96",
	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

response = requests.get(url, headers=headers)

r=response.json()
#pprint.pprint(r)
df=pd.DataFrame(r)
#pprint.pprint(df)
#print(r)
#st.write(r)

#import mysql.connector

# JSON-like data
#data = {
#    'category': 'TRENDING SEARCHES',
#    'player': [
#        {'faceImageId': 182026, 'id': '12140', 'name': 'Rohit Paudel', 'teamName': 'Nepal'},
#        {'faceImageId': 351889, 'id': '13682', 'name': 'Pathum Nissanka', 'teamName': 'Sri Lanka'},
#        {'faceImageId': 582340, 'id': '23616', 'name': 'Brian Bennett', 'teamName': 'Zimbabwe'},
#        {'faceImageId': 182026, 'id': '1457262', 'name': 'Arun Yadav', 'teamName': 'Tanzania'},
#        {'faceImageId': 182026, 'id': '21873', 'name': 'Ridwan Abdulkareem', 'teamName': 'Nigeria'},
#        {'faceImageId': 244634, 'id': '9885', 'name': 'JJ Smit', 'teamName': 'Namibia'},
#        {'faceImageId': 616446, 'id': '12160', 'name': 'Shaheen Afridi', 'teamName': 'Pakistan'},
#        {'faceImageId': 153963, 'id': '12086', 'name': 'Abhishek Sharma', 'teamName': 'India'},
#        {'faceImageId': 182026, 'id': '9804', 'name': 'Hussain Talat', 'teamName': 'Pakistan'},
#        {'faceImageId': 244660, 'id': '8435', 'name': 'Akeal Hosein', 'teamName': 'West Indies'}
#    ]
#}

# MySQL connection
#conn = mysql.connector.connect(
#                                host='gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
#                                user='4WVDZuAtFtoRPZC.root',
#                                password='VXKozLiQluzZ7a9c',
#                                port = 4000,
#                               database ='cricbuzz'
#)
#cursor = conn.cursor()

# Insert players
#for p in data['player']:
 #   cursor.execute("""
 #       INSERT INTO trending_players (player_id, name, team_name, face_image_id, category)
 #       VALUES (%s, %s, %s, %s, %s)
 #       """, (p['id'], p['name'], p['teamName'], p['faceImageId'], data['category'])
 #   )

#conn.commit()
#cursor.close()
#conn.close()
#print("✅ Data inserted successfully")



#url1 = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/rankings/batsmen"

#querystring1 = {"formatType":"test"}

#headers1 = {
#	"x-rapidapi-key": "369ff7e5bbmsha24c9a34114b9a9p194695jsndf5ddc6cac96",
#	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
#}

#response1 = requests.get(url1, headers1=headers1, params=querystring1)
#r1=response1.json()
#pprint.pprint(r['rank'])
#df = pd.DataFrame(r['rank'])
#print(df)


















