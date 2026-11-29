import streamlit as st 

st.title("Attractions Information Page")
st.write("Here is our main attractions!")

#Dictionary containing: name, image and description
attractions = [
    {
        "name": "Tower of Terror",
        "image_url": "https://d23.com/app/uploads/2019/07/1180w-600h_072219_tower-of-terror-fun-facts.jpg",
        "description": "Brace yourself for a sudden vertical drop inside a haunted high-rise hotel."
    },
    {
        "name": "Historical Skyride",
        "image_url": "https://sentosa.skylineluge.com/cdn-cgi/image/quality=85,f=auto,fit=cover/https://media.skylineluge.com/sentosa/media/uploads/2024/04/19042846/Skyline-Luge-Singapore_family-ride-the-skyride-charilift_L.jpg",
        "description": "A slow skyride chair with great views of Singapore's oceans."
    },
    {
        "name": "Jurassic Park River Adventure",
        "image_url": "https://images.foxtv.com/static.fox35orlando.com/www.fox35orlando.com/content/uploads/2026/01/1280/720/wofl-jurassic-park-river-adventure-universal.jpg?ve=1&tl=1",
        "description": "Hop aboard a circular raft and splash through winding waterways filled with life-size historical dinosaurs."
    }
]

# Loop through each attraction and display it inside a bordered card
for attraction in attractions:
    with st.container(border=True):
        # 1. Header of attraction
        st.header(attraction["name"])

        # 2. Image from URL
        st.image(attraction["image_url"], width=720)

        # 3. Basic description
        st.write(attraction["description"])