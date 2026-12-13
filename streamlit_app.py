import streamlit as st

st.set_page_config(page_title="Cricket Now 360 | APL 2026 Guide", page_icon="🏏", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
      [data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none !important; }
      .stApp { background: radial-gradient(circle at top, #16306e 0, #071633 42%, #030918 100%); }
      .block-container { max-width: 980px; padding: 2.2rem 1.2rem 4rem; }
      .wrap { color: #f8f1dc; font-family: Georgia, 'Times New Roman', serif; }
      .hero { text-align: center; padding: 58px 34px; border: 1px solid #d9ad45; border-radius: 30px;
              background: linear-gradient(145deg, rgba(22,48,110,.96), rgba(4,13,36,.98));
              box-shadow: 0 24px 70px rgba(0,0,0,.45), inset 0 0 0 6px rgba(217,173,69,.08); }
      .eyebrow { color: #f2cf63; letter-spacing: .34em; font: 700 .82rem Arial, sans-serif; text-transform: uppercase; }
      h1 { color: #fff7df; font-size: clamp(2.4rem, 6vw, 4.7rem); line-height: 1.05; margin: 22px 0; }
      .lead { max-width: 760px; margin: 0 auto; color: #e8dfc7; font: 1.18rem/1.8 Arial, sans-serif; }
      section { margin-top: 28px; padding: 34px 38px; border: 1px solid rgba(217,173,69,.55); border-radius: 24px;
                background: linear-gradient(150deg, rgba(13,34,79,.94), rgba(5,15,40,.96));
                box-shadow: 0 18px 48px rgba(0,0,0,.32); }
      h2 { color: #f2cf63; font-size: clamp(1.65rem, 3.4vw, 2.35rem); margin: 0 0 18px; }
      p { color: #f3ecd9; font: 1.06rem/1.88 Arial, sans-serif; margin: 0 0 18px; }
      p:last-child { margin-bottom: 0; }
      a { color: #ffd95e; font-weight: 700; text-decoration-color: #d9ad45; text-underline-offset: 4px; }
      a:hover { color: #ffffff; }
      .page-footer { text-align: center; color: #d9c98f; padding: 34px 10px 4px; font: 700 .95rem Arial, sans-serif; letter-spacing: .08em; }
      @media (max-width: 640px) { .hero, section { padding: 30px 22px; } }
    </style>
    <main class="wrap">
      <header class="hero">
        <div class="eyebrow">Cricket Now 360</div>
        <h1>APL 2026 Guide: Teams, Fixtures, Standings and T20 Action</h1>
        <p class="lead">Welcome to Cricket Now 360, your clear and practical guide to the Afghan Premier League season, with the teams, fixtures, standings and storylines supporters need in one place.</p>
      </header>
      <section>
        <h2>What Is the APL?</h2>
        <p>The Afghan Premier League is Afghanistan's franchise Twenty20 competition, built around fast matches, emerging talent, experienced internationals and regional pride. For many supporters, it is both a showcase for the next generation and a celebration of how deeply cricket runs through Afghan communities at home and abroad.</p>
        <p>Start with the official home of <a href="https://aplcricketleague.com/">APL 2026</a> for tournament updates, announcements and the essential information every follower should check before the first ball is bowled each season.</p>
      </section>
      <section>
        <h2>Fixtures and Match Planning</h2>
        <p>A Twenty20 league moves quickly, so planning ahead helps supporters avoid missing the matches that matter most. Opening fixtures set the tone, local rivalries carry extra emotion, and the closing group games often decide which teams carry momentum into the knockout rounds under pressure.</p>
        <p>Use the <a href="https://aplcricketleague.com/schedule/">Afghan Premier League schedule</a> to follow dates, venues and start times, then check again close to match day because broadcast plans and playing conditions can change.</p>
      </section>
      <section>
        <h2>Points Table and Playoff Race</h2>
        <p>In a compact league, net run rate can become almost as important as winning. One heavy defeat may damage a campaign for days, while a fearless chase can lift a team above rivals even when the points column looks crowded and unforgiving late.</p>
        <p>Check the <a href="https://aplcricketleague.com/points-table/">APL points table</a> after every match to track wins, losses, points and net run rate, especially when several teams are separated only by the smallest margins.</p>
      </section>
      <section>
        <h2>Teams, Players and Storylines</h2>
        <p>The strongest APL storylines usually combine established Afghan internationals with young players trying to announce themselves. A teenager who bowls one brave spell, fields brilliantly or finishes a tense chase can change how selectors, franchises and supporters view his future almost overnight in tournament cricket.</p>
        <p>Squad balance matters too. A side with reliable opening batters, flexible middle-order options, death bowling and calm leadership can adapt when pitches slow down, dew arrives or early wickets force a completely different plan during a high-pressure evening match.</p>
      </section>
      <section>
        <h2>How to Follow Every Match</h2>
        <p>Following a short tournament well means building small habits. Check the fixture list in the morning, note the toss and playing elevens, watch how the pitch behaves in the first six overs, and keep an eye on required run rate rather than only the score.</p>
        <p>For another route into fixtures, teams and tournament coverage, explore <a href="https://aplt20league.com/">APL T20</a> and compare the latest updates before deciding which matches deserve a place in your viewing calendar this year.</p>
      </section>
      <section>
        <h2>Why the APL Matters</h2>
        <p>Beyond results, the league gives Afghan cricket a visible stage where local identity, professional ambition and supporter passion meet. Regional teams help fans feel represented, while franchise structures teach young players about preparation, analysis, recovery and performing when expectations rise beyond a single match.</p>
        <p>That development pathway matters for the national team as well. Performances under lights, against quality spin and pace, can reveal temperament that practice sessions rarely show. Coaches learn who communicates clearly, who adapts after failure and who stays composed when one over changes everything.</p>
      </section>
      <section>
        <h2>Your APL 2026 Checklist</h2>
        <p>Before the season begins, choose the teams you want to follow, save the key fixture dates, learn the playoff format and decide how you will track the table. Then enjoy the noise, colour and unpredictability that make Twenty20 cricket in Afghanistan feel personal, urgent and alive.</p>
      </section>
      <div class="page-footer">Cricket Now 360 • APL 2026 Guide</div>
    </main>
    """,
    unsafe_allow_html=True,
)
