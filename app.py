import streamlit as st
import pandas as pd

def recommend(movies_data,list_of_all_titles,movie_name):
    
    import numpy as np
    import pandas as pd
    import difflib
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    
    selected_features = ['Genre', 'Released_Year', 'Director', 'Star1', 'Star2']
    for feature in selected_features:
       movies_data[feature] = movies_data[feature].fillna('')
    combined_features = movies_data['Genre'] + ' ' + movies_data['Director'] + ' ' + movies_data['Released_Year'] + ' ' + movies_data['Star1'] + ' ' + movies_data['Star2']
    vectorizer = TfidfVectorizer()
    feature_vectors = vectorizer.fit_transform(combined_features)
    similarity = cosine_similarity(feature_vectors)


    find_close_match = difflib.get_close_matches(movie_name, list_of_all_titles)

    if len(find_close_match) == 0:
      print(f"No close match found for '{movie_name}' in the movie titles.")
    else:
      close_match = find_close_match[0]
      index_of_the_movie = movies_data[movies_data['Series_Title'] == close_match].index[0]
      similarity_score = list(enumerate(similarity[index_of_the_movie]))
      sorted_similarity_movies = sorted(similarity_score, key = lambda x:x[1], reverse = True)
      print('movies suggested for you: \n')
      i = 1
      name = []
      post = []
      for movie in sorted_similarity_movies:
        index = movie[0]
        title_from_index = movies_data.loc[index, 'Series_Title']
        poster_from_index = movies_data.loc[index, 'Poster_Link']
        if(i<10):
          name.append(title_from_index)
          post.append(poster_from_index)
          # st.image(poster_from_index,width=200)
          # st.text(title_from_index)
          i+=1
      return name,post


st.title("Movie Recommender System")

data = pd.read_csv('movies.csv')
movies_list = data['Series_Title'].tolist()

option = st.selectbox(
'Enter a movie you like:',
movies_list)

if st.button('Recommend'):
    recommendations,post = recommend(data,movies_list,option)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(post[0],width=420)
        st.text(recommendations[0])
    with col2:
        st.image(post[1],width=420)
        st.text(recommendations[1])
    with col3:
        st.image(post[2],width=420)
        st.text(recommendations[2])
    with col4:
        st.image(post[3],width=420)
        st.text(recommendations[3])
    with col5:
        st.image(post[4],width=420)
        st.text(recommendations[4])
else:
   st.warning("Click Recommend")









    