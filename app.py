from flask import Flask, render_template

app = Flask(__name__, template_folder='template')

# Apna Class 8 se 12 tak ka data yahan edit kar sakte ho
milestones = [
    {
        "class": "Class 8th",
        "title": "Shuruat aur Interest",
        "desc": "Class 8th (2020 21) felt like life had hit the pause button. Instead of packing bags and rushing to school in uniform, 
        my routine shrunk to logging into Zoom calls in a t-shirt with a cup of chai on the side. "Am I audible?" became the new morning attendance,
         and hanging out with friends moved entirely to WhatsApp groups and games.
         Most of the year passed quietly inside four walls, which felt strange and a little lonely at first. Still, 
         with all that unexpected free time, I learned how to slow down, figure out new interests online, and adapt when nothing went according to plan.
         Looking back, it was a weird, quiet chapter simple, slightly blurry, and definitely unforgettable.."},
    {
        "class": "Class 9th",
        "title": "Foundation Year",
        "desc": "Class 9th (2021 22) felt like finally hitting the play button again. After a quiet year behind screens, 
        walking back into school to meet friends, play real games, and laugh in class felt unreal. 
        It was also the year I stepped out of my comfort zone participating in Olympiads and inter-school events, 
        while taking my first step into tech by learning HTML. 
        Looking back, it was that energetic reset where school felt alive again and new interests quietly began.."},
    {
        "class": "Class 10th",
        "title": "Board Exams (84%)",
        "desc": "Class 10th (2022 23) was a constant balancing act between the looming pressure of board exams and the excitement of actually building things.
        While days were filled with endless revisions and mock tests for the boards,
        the Atal Tinkering Lab became my favourite escape where I got my first real introduction to AI and started learning Arduino Uno.
        Thats also when I jumped into a Robowars battlebot competition, turning wires and code into something that actually fought in an arena.
        It was stressful at times, but looking back, Class 10th was the year theory met hands-on tech and honestly,
        I came out of it with 84% and a much clearer idea of what I loved doing."},
    {
        "class": "Class 11th",
        "title": "Coding aur Tech Exploration",
        "desc": "Class 11th (2023 24) started with a classic decision taking PCM with the idea that it keeps every single door open for the future. 
        While the syllabus suddenly got a lot heavier, this was also the year I stepped into the spotlight outside the classroom.
        I focused heavily on hosting, anchoring, and public speaking, took part in more events, and even earned academic scholar awards along the way.
        On the tech side, I moved beyond basics and started learning Python. Looking back,
        Class 11th was all about finding my voice on stage while keeping my options and my curiosity for coding wide open."},
    {
        "class": "Class 12th",
        "title": "Board Exams (80%) & Projects",
        "desc": "Class 12th (2024 25) was the big finale juggling the nonstop grind of board exams and the JEE journey all at once.
         Most days revolved around mock tests, formulas, and keeping the momentum going until the finish line. 
         On the tech side, I focused on getting properly comfortable with Python and MySQL, 
         while trying to squeeze in some web development on the side whenever I got a breather. It was intense and exhausting, 
        but wrapping up school with 80% in boards and a solid coding foundation felt like the right way to close that chapter and step into college"}
]

@app.route('/')
def home():
    return render_template('index.html', name="Devdutt Sharma", milestones=milestones)

if __name__ == '__main__':
    app.run(debug=True)
