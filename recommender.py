import numpy as np 

pop = float(input("Rate Pop Genre (0-10): "))
rap = float(input("Rate Rap Genre (0-10): "))
rock = float(input("Rate Rock Genre (0-10): "))

user = np.array([pop, rap, rock])

print("\nYour music preference vector:", user)

#Presentation Note: rows represent specific song, cols represent genre

songs = np.array([
    [1.0, 0.1, 0.2], #Dancing Queen (ABBA)
    [0.1, 1.0, 0.2], #Timeless (The Weeknd)
    [0.1, 0.2, 1.0], #Hotel California (Eagles)
])

song_names = ["Dancing Queen", "Timeless", "Hotel California"]

print("\nSong matrix:")
print(songs)

scores = np.dot(songs,user)
print("\nRecommendation scores:")

for i in range(len(song_names)):
    print(song_names[i], ":", round(scores[i], 2))

best_song_index = np.argmax(scores)

print("\nRecommended song:", song_names[best_song_index])
