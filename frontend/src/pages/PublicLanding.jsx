import "./PublicLanding.css";

const steps = [
  ["Join your community", "Create an account with your McGill or Concordia student email."],
  ["Share your preferences", "Tell us about your budget, schedule, and living habits."],
  ["Meet your matches", "Browse compatible profiles and start a conversation."],
];

export default function PublicLanding({ setPage }) {
  const openPage = (page) => {
    window.scrollTo(0, 0);
    setPage(page);
  };

  return (
    <div className="public-landing">
      <header className="public-landing-header">
        <nav className="public-landing-wrap" aria-label="Main navigation">
          <a className="public-brand" href="#top">
            <img src="/images/matchmyroom-logo.png" alt="" width="40" height="40" />
            MatchMyRoom
          </a>
          <div className="public-landing-links">
            <a className="public-how-link" href="#how-it-works">How it works</a>
            <button className="public-link" onClick={() => openPage("login")}>Log in</button>
            <button className="public-button" onClick={() => openPage("signup")}>Get started</button>
          </div>
        </nav>
      </header>

      <main id="top">
        <section className="public-landing-wrap public-hero" aria-labelledby="public-heading">
          <div>
            <p className="public-eyebrow">For students in Montréal</p>
            <h1 id="public-heading"><span>Find your people.</span> Feel at home.</h1>
            <p className="public-intro">Meet McGill and Concordia students looking for a roommate. Share what matters to you, find compatible people, and start a conversation.</p>
            <div className="public-actions">
              <button className="public-button" onClick={() => openPage("signup")}>Find your roommate</button>
              <a className="public-button public-button-secondary" href="#how-it-works">See how it works</a>
            </div>
          </div>
          <figure>
            <img src="/images/campus-hero.jpg" alt="McGill’s Arts Building framed by autumn trees" fetchPriority="high" />
            <figcaption>McGill University, Montréal</figcaption>
          </figure>
        </section>

        <section id="how-it-works" className="public-steps" aria-labelledby="public-steps-heading">
          <div className="public-landing-wrap">
            <p className="public-eyebrow">How it works</p>
            <h2 id="public-steps-heading">From introduction to move-in.</h2>
            <ol>
              {steps.map(([title, description]) => (
                <li key={title}>
                  <h3>{title}</h3>
                  <p>{description}</p>
                </li>
              ))}
            </ol>
          </div>
        </section>

        <section className="public-landing-wrap public-campus" aria-labelledby="public-campus-heading">
          <div>
            <h2 id="public-campus-heading">More than a room.</h2>
            <p>The people you live with shape your day. Find students across McGill and Concordia whose routines and preferences fit yours.</p>
            <button className="public-button" onClick={() => openPage("signup")}>Create an account</button>
          </div>
          <div className="public-campus-photos">
            <img src="/images/main-redpath-oct2024_0.jpg" alt="McGill’s Redpath Museum" loading="lazy" width="560" height="380" />
            <img src="/images/667dd422ff53d8e3758e35c8_5279916243_96267b8e32_b.jpeg" alt="Concordia University campus" loading="lazy" width="560" height="380" />
          </div>
        </section>
      </main>

      <footer className="public-footer">
        <div className="public-landing-wrap">
          <span>© {new Date().getFullYear()} MatchMyRoom</span>
          <button className="public-link" onClick={() => openPage("tos")}>Terms of Service</button>
        </div>
      </footer>
    </div>
  );
}
