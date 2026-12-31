import {
  ArrowRight,
  Bot,
  Check,
  Headphones,
  MessageCircle,
  Sparkles,
  Tag,
} from "lucide-react";
import { Link } from "react-router-dom";
import "./Landing.css";

const features = [
  {
    icon: Tag,
    title: "Smarter ticket triage",
    description:
      "Use AI-powered classification and sentiment analysis to understand incoming requests faster.",
  },
  {
    icon: Sparkles,
    title: "Helpful answers, grounded in your FAQs",
    description:
      "Find relevant support information and help your team respond with confidence.",
  },
  {
    icon: MessageCircle,
    title: "One clear conversation",
    description:
      "Keep customer and agent messages connected to the ticket from first reply to resolution.",
  },
];

function Landing() {
  return (
    <div className="landing-page">
      <header className="landing-header">
        <div className="landing-header-inner">
          <Link className="landing-brand" to="/" aria-label="AI Support home">
            <span className="landing-brand-icon">
              <Headphones size={21} />
            </span>
            <span>AI Support</span>
          </Link>

          <nav className="landing-nav" aria-label="Main navigation">
            <a href="#features">Features</a>
            <a href="#how-it-works">How it works</a>
            <Link to="/demo">Try demo</Link>
          </nav>

          <div className="landing-header-actions">
            <Link className="landing-sign-in" to="/login">
              Sign in
            </Link>
            <Link className="landing-button landing-button-small" to="/register">
              Get started <ArrowRight size={16} />
            </Link>
          </div>
        </div>
      </header>

      <main>
        <section className="landing-hero">
          <div className="landing-hero-inner">
            <div className="landing-hero-copy">
              <div className="landing-eyebrow">
                <span className="landing-eyebrow-icon">
                  <Sparkles size={15} />
                </span>
                Customer support, made clearer
              </div>
              <h1>
                Great support starts with a <span>smarter response.</span>
              </h1>
              <p className="landing-hero-description">
                Bring customer questions, AI-powered insights, and your support
                team together in one simple place.
              </p>
              <div className="landing-hero-actions">
                <Link className="landing-button" to="/register">
                  Create your account <ArrowRight size={17} />
                </Link>
                <Link className="landing-text-link" to="/demo">
                  Try the demo <ArrowRight size={16} />
                </Link>
              </div>
              <p className="landing-login-prompt">
                Already have an account? <Link to="/login">Sign in</Link>
              </p>
              <div className="landing-reassurance">
                <Check size={16} />
                A shared workspace for customers, agents, and admins
              </div>
            </div>

            <div className="landing-hero-visual" aria-label="Example support ticket preview">
              <div className="landing-orbit landing-orbit-one" />
              <div className="landing-orbit landing-orbit-two" />
              <div className="landing-ticket-card">
                <div className="landing-ticket-topline">
                  <span className="landing-ticket-label">
                    <MessageCircle size={15} /> Example ticket
                  </span>
                  <span className="landing-ticket-status">Open</span>
                </div>
                <h2>Can you help me update my account details?</h2>
                <p className="landing-ticket-subtitle">
                  A customer request, organized and ready for your team.
                </p>
                <div className="landing-ticket-divider" />
                <div className="landing-ticket-meta">
                  <div className="landing-avatar">JD</div>
                  <div>
                    <strong>Jordan Davis</strong>
                    <span>Customer</span>
                  </div>
                  <span className="landing-ticket-category">Account</span>
                </div>
                <div className="landing-ai-note">
                  <div className="landing-ai-note-icon">
                    <Bot size={17} />
                  </div>
                  <div>
                    <strong>AI-assisted insight</strong>
                    <p>Review the request and guide the customer to the next step.</p>
                  </div>
                </div>
                <div className="landing-ticket-footer">
                  <span><span className="landing-status-dot" /> Ready for your team</span>
                  <ArrowRight size={16} />
                </div>
              </div>
              <div className="landing-floating-badge">
                <span className="landing-floating-badge-icon">
                  <Check size={15} />
                </span>
                Organized from the start
              </div>
            </div>
          </div>
        </section>

        <section className="landing-features" id="features">
          <div className="landing-section-inner">
            <div className="landing-section-heading">
              <span className="landing-section-kicker">One connected workflow</span>
              <h2>Support that keeps every detail in reach.</h2>
              <p>
                Give your team the tools to manage requests thoughtfully, from
                the first question through follow-up.
              </p>
            </div>
            <div className="landing-feature-grid">
              {features.map(({ icon: Icon, title, description }) => (
                <article className="landing-feature-card" key={title}>
                  <span className="landing-feature-icon">
                    <Icon size={21} />
                  </span>
                  <h3>{title}</h3>
                  <p>{description}</p>
                </article>
              ))}
            </div>
          </div>
        </section>

        <section className="landing-process" id="how-it-works">
          <div className="landing-process-inner">
            <div className="landing-process-copy">
              <span className="landing-section-kicker">How it works</span>
              <h2>From question to helpful response.</h2>
              <p>
                Make it easy to see what needs attention and keep the right
                people in the loop.
              </p>
              <Link className="landing-text-link" to="/register">
                Get started <ArrowRight size={16} />
              </Link>
            </div>
            <div className="landing-steps">
              <div className="landing-step">
                <span className="landing-step-number">01</span>
                <div>
                  <h3>Capture the request</h3>
                  <p>Customers submit and track their support tickets.</p>
                </div>
              </div>
              <div className="landing-step">
                <span className="landing-step-number">02</span>
                <div>
                  <h3>Understand the issue</h3>
                  <p>AI classification and FAQ insights help provide context.</p>
                </div>
              </div>
              <div className="landing-step">
                <span className="landing-step-number">03</span>
                <div>
                  <h3>Respond as a team</h3>
                  <p>Agents follow up while everyone stays on the same page.</p>
                </div>
              </div>
            </div>
          </div>
        </section>

        <section className="landing-cta">
          <div className="landing-cta-inner">
            <div>
              <span className="landing-section-kicker">Ready when you are</span>
              <h2>Make every support conversation count.</h2>
            </div>
            <Link className="landing-button landing-button-light" to="/register">
              Create your account <ArrowRight size={17} />
            </Link>
          </div>
        </section>
      </main>

      <footer className="landing-footer">
        <Link className="landing-brand" to="/">
          <span className="landing-brand-icon">
            <Headphones size={19} />
          </span>
          <span>AI Support</span>
        </Link>
        <span>AI-powered customer support, all in one place.</span>
        <Link to="/login">Sign in</Link>
      </footer>
    </div>
  );
}

export default Landing;
