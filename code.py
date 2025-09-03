
def checkIfDuplicate(userL, otherL):
  """
  This function takes in two lists, userL and otherL, and returns a boolean value to determine if the two are duplicates of each other, meaning they have the same elements and no differing elements. The order does not matter here.
  """
  for artist in userL:
    if artist not in otherL:
      return False
  for artist in otherL:
    if artist not in userL:
      return False
  return True

def getRecommendations(filename, username):
  """
  This function returns a list of recommended artists based on the recommendations of other users.
  """
  file = open(filename, 'r')
  content = file.read()
  file.close()
  users = content.split('\n')
  if users[-1] == '':
    users = users[0:-1]
  if users[0] == users[-1]:
    print('No recommendations available at this time.')
    return
  database = {}
  for user in users:
      temp = user.split(':') #temp is a list where the first element is the user and the second element is the artists they listen to
      database[temp[0].strip()] = temp[1].strip()


  #creating a dictionary where each element is 'user' : (number of similar artists)
  sortedDatabase = {} 
  for user in database:
      sortedDatabase[user] = 0
      if user != username and user[-1] != '$':
          artists1 = database[username].split(',')
          artists2 = database[user].split(',')
          if not checkIfDuplicate(artists1, artists2):
            for artist in artists1:
                if artist in artists2:
                    sortedDatabase[user] += 1
  #finds the previous user with the most similar artists compared to the current user
  mostSimilarUser = '' 
  similarity = 0
  for user in sortedDatabase:
      if user!= username:
          if sortedDatabase[user] > similarity:
              similarity = sortedDatabase[user]
              mostSimilarUser = user
  #in case there are no previous users with similar artists
  if similarity == 0:
      print('No recommendations available at this time.')
      return

  #creates a list of artists that are not included in the current user's preferences
  recommendations = []
  if mostSimilarUser == '':
    print('No recommendations available at this time.')
    return
  for artist in database[mostSimilarUser].split(','):
          if artist not in database[username]:
              recommendations += [artist]

  #returns recommendations only if it isn't empty
  if recommendations == []:
    print('No recommendations available at this time.')
  else:
    recommendations.sort()
    for artist in recommendations:
      print(artist.strip())
    

def showPreferences(filename, username):
  """
  This function prints the artists that the user entered as preferences.
  """
  file = open(filename, 'r')
  content = file.read()
  file.close()
  users = content.split('\n')
  if users[-1] == '':
    users = users[0:-1]

  database = {}
  for user in users:
      temp = user.split(':') #temp is a list where the first element is the user and the second element is the artists they listen to
      database[temp[0].strip()] = temp[1].strip()
  for artist in database[username].split(','):
      print(artist)

def deletePreferences(filename, username):
  """
  This function deletes the preferences of a user from the database.
  """

  showPreferences(filename, username)
  while True:
    file = open(filename, 'r')
    content = file.read()
    file.close()
    users = content.split('\n')
    if users[-1] == '':
      users = users[0:-1]
    database = {}
    for user in users:
      temp = user.split(':') #temp is a list where the first element is the user and the second element is the artists they listen to
      database[temp[0].strip()] = temp[1].strip()
    artistToDelete = input('Enter the name of the artist you would like to delete:\n')
    L = database[username].split(',')
    if artistToDelete == '':
      break
    elif artistToDelete in L:
      L.remove(artistToDelete)
    newString = ''
    for artist in L:
      if artist == L[-1]:
          newString += artist
      else:
          newString += artist + ','

    updatedContent = ''
    for user in database:
        if user == username:
              updatedContent += username + ':' + newString + '\n'
        else:
              updatedContent += user + ':' + database[user] + '\n'


    myfile = open(filename, "w")
    myfile.write(updatedContent.strip())
    myfile.close()


      
    
    

def sortDB(DB):
  '''
  Takes as input a dictionary representing a database of the form {username:[artist1, artist2, ...]}
  Returns a dictionary of the same form but the usernames (keys) are sorted in alphabetical order from A to Z
  '''
  sortedDB = {}
  usernames = DB.keys()
  sortedUsernames = []
  for username in usernames: 
      if sortedUsernames == []:
          sortedUsernames.append(username)
      else:
          for i in range(len(sortedUsernames)):
              if sortedUsernames[i][0] > username[0]:
                  sortedUsernames = sortedUsernames[:i] + [username] + sortedUsernames[i:]
              elif i == len(sortedUsernames) - 1:
                  sortedUsernames.append(username)
  for username in sortedUsernames:
      sortedDB[username] = DB[username]
  return sortedDB

def saveQuit(filename, DB):
  '''
  Takes as input a dictionary representing a database of the form {username:[artist1, artist2, ...]}
  Makes sure that the database's keys are alphabetically sorted, artists are in titlecase, and trailing spaces and newlines are removed
  Saves the database to a text file called "musicrecplus.txt" in text form as follows:
  username1:Artist1Artist2Artist3...\nusername2:Artist1Artist2Artist3...
  '''
  sortedDB = sortDB(DB)
  DBStr = ""
  for username, artistList in sortedDB.items():

      artists = ""
      for artist in artistList:
          artists += f"{artist.title()},"
      artists = artists.rstrip(",")
      DBStr += f"{username}:{artists}\n"
  DBStr.rstrip("\n")
  with open(filename, "w") as f:
      f.write(DBStr)

def loadDatabase(filename):
  '''
  Opens database from file and sorts it alphabetically by username.
  If the databse file does not yet exist, this creates it.
  returns the database converted to a dictionary of the form {username:listOfArtists}
  '''
  try:
      with open(filename, "r") as f:
          f_lines = f.readlines()
      DB = {}
      for line in f_lines:
          DB[line.split(":")[0]] = line.split(":")[1].strip("\n").split(",")
      sortedDB = sortDB(DB)
      return sortedDB
  except FileNotFoundError:
      with open(filename, "w") as f:
          pass
      return {}

def enterPreferences(filename, username, DB):
  '''
  Prompts user to input as many artists that they prefer as they want
  When they are done updates the database
  '''
  DB[username] = []
  run = True
  while run:
    artistInput = input("Enter an artist that you like ( Enter to finish ): ")
    if artistInput == "":
      run = False
    DB[username] += [artistInput]
  saveQuit(filename, DB)

def mainLoop():
  '''
  Initializes the database
  Begins by asking for a username, and allows the user to access the main menu if they are an existing user,
  or allows them to set up a new user entry in the database if they are a new user.
  The menu repeatedly asks the user which actions to take until they choose "q" to save and quit.
  '''
  fancyMode = True
  # Change fancyMode to True to access the extra credit features: Delete Preferences and Show Preferences
  
  filename="musicrecplus.txt"
  
  # this will be used to check if a user already exists and to save the databse at the end
  DB = loadDatabase(filename)
  run = False

  usernameInput = input("Enter your name (put a $ symbol after your name if you wish your preferences to remain private):\n")
  for username in DB:
    if username == usernameInput:
        run = True
        break
    elif username == usernameInput + "$":
       usernameInput += "$"
       run = True
       break
  if not run:
    enterPreferences(filename, usernameInput, DB)
    DB = loadDatabase(filename)
  run = True
  while run:
    if fancyMode:
      print("""please choose one of these extra credit options or choose from the menu below:
s - Show preferences
d - Delete preferences
""")
    #  the menu must appear exactly as the instructions, so additional features are given in the above print statement
    action = input("""Enter a letter to choose an option:
e - Enter preferences
r - Get recommendations
p - Show most popular artists
h - How popular is the most popular
m - Which user has the most likes
q - Save and quit\n""")
    if action == "e":
      enterPreferences(filename, usernameInput, DB)
      DB = loadDatabase(filename)
    elif action == "r":
      getRecommendations(filename, usernameInput)
      pass
    elif action == "p":
      mostPopular(filename)
      pass
    elif action == "h":
      howPopular(filename)
      pass
    elif action == "m":
      mostLikes(filename)
      pass
    elif action == "q":
      # call loadDatabase again here so that chnages made to it during the runtime of the program will be saved also
      DB = loadDatabase(filename)
      saveQuit(filename, DB)
      run = False
    elif action == "s" and fancyMode:
      showPreferences(filename, usernameInput)
    elif action == "d" and fancyMode:
      deletePreferences(filename, usernameInput)
      pass
    else:
      # input did not match any of these cases, so run this loop and display the menu again
      continue

def loadUsers(fileName):
  ''' Reads in a file of stored users' preferences stored in the file     
      'fileName'.Returns a dictionary containing a mapping of user
      names to a list of preferred artists'''
  file = open(fileName, 'r')
  userDict = {}
  for line in file:
      [userName, artists] = line.strip().split(":")
      if userName[-1] != "$":
        artistsList = artists.split(",")
        artistsList.sort()
        userDict[userName] = artistsList
  file.close()
  return userDict

def mostPopular(fileName):
  """Print the top 3 artists that are liked by the most users"""
  artists = list(loadUsers(fileName).values())
  count = {}
  for artistList in artists:
      for artist in artistList:
          # print(artist)
          # this print is here for debugging
          if count == []:
              print('Sorry, no artists found')
          elif artist in count:
              count[artist] += 1
          else:
              count[artist] = 1
  # print(count)
  # this print is here for debugging
  sortedCount = sorted(count.items(), key = lambda x:x[1])
  topthree = sortedCount[-3:]
  for i in range(-1, -4, -1):
      curArtist = topthree[i][0]
      print(curArtist)

def howPopular(fileName):
  """Prints the number of likes the most popular artist received"""
  artists = list(loadUsers(fileName).values())
  count = {}
  for artistList in artists:
      for artist in artistList:
          # print(artist)
          # this print is here for debugging
          if count == []:
              print('Sorry, no artists found')
          elif artist in count:
              count[artist] += 1
          else:
              count[artist] = 1
  # print(count)
  # this print is here for debugging
  sortedCount = sorted(count.items(), key = lambda x:x[1])
  top = sortedCount[-1][1]
  print(top)

def mostLikes(fileName):
  """Print the full name(s) of the user(s) who like(s) the most artists"""
  artist = loadUsers(fileName)
  count = 0
  for artistList in artist:
    if count == []:
      print('Sorry, no user found')
    elif len(artist[artistList]) > count:
      count = len(artist[artistList])
      y = artistList
  # return y
  print(y)
  
mainLoop()
