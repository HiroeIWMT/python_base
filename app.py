import streamlit as st
from PIL import Image
st.title('hare app python')
st.caption('caption!!!')
st.subheader('自己紹介')
st.text('i am hiroe')

code = '''
import streamlit as st

st.title('codeが読めるよ')
'''
st.code(code, language='python')

#画像
image = Image.open('UKVS4235.JPEG')
st.image(image, width=200)
#動画
#video_file = open('MVI_0059.MP4', 'rb')
#video_bytes = video_file.read()
#st.video(video_bytes)


#print(name)

with st.form(key='profile_form'):
    #input
    name = st.text_input('お名前を入力してください')
    ad = st.text_input('住所')

    #select box
    age_category = st.radio(
        'ages',
        ('kids','adults'))

    hobby = st.multiselect(
        '趣味',
        ('料理','読書','アニメ','ベイブレード')   )

    submit_btn = st.form_submit_button('送信する')
    cancel_btn = st.form_submit_button('キャンセルする')

    if submit_btn:
        st.text(f'ようこそ!{name}{ad}')
        st.text(f'ages!{age_category}')
        st.text(f'趣味リスト: {",".join(hobby)}')
#submit_btn = st.button('送信する')
#cancel_btn = st.button('キャンセルする')
