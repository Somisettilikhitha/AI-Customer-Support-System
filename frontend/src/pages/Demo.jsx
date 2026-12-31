import { useState } from "react";
import {
  ArrowLeft,
  ArrowRight,
  Bot,
  CheckCircle2,
  Clock3,
  Headphones,
  MessageCircle,
  Ticket,
  Users,
} from "lucide-react";
import { Link } from "react-router-dom";
import "./Demo.css";

const demoRoles = {
  customer: {
    label: "Customer",
    icon: MessageCircle,
    name: "Jordan Davis",
    role: "Customer view",
    heading: "Your support overview",
    description: "Keep track of requests and replies in one place.",
    metrics: [
      { label: "Open tickets", value: "2", icon: Ticket },
      { label: "Awaiting reply", value: "1", icon: Clock3 },
      { label: "Resolved", value: "8", icon: CheckCircle2 },
    ],
    tickets: [
      {
        id: "TKT-2048",
        subject: "Update my account details",
        category: "Account",
        status: "In progress",
        tone: "blue",
      },
      {
        id: "TKT-2031",
        subject: "Question about my recent payment",
        category: "Billing",
        status: "Awaiting reply",
        tone: "amber",
      },
    ],
    insightTitle: "Suggested help",
    insight:
      "Find answers to common account and billing questions in the support FAQs.",
  },
  agent: {
    label: "Agent",
    icon: Headphones,
    name: "Alex Morgan",
    role: "Support agent view",
    heading: "Your ticket queue",
    description: "Review assigned requests and AI-assisted context.",
    metrics: [
      { label: "Assigned to you", value: "6", icon: Ticket },
      { label: "Needs attention", value: "2", icon: Clock3 },
      { label: "Resolved today", value: "4", icon: CheckCircle2 },
    ],
    tickets: [
      {
        id: "TKT-2048",
        subject: "Update my account details",
        category: "Account",
        status: "In progress",
        tone: "blue",
      },
      {
        id: "TKT-2044",
        subject: "Can't access my dashboard",
        category: "Technical",
        status: "High priority",
        tone: "rose",
      },
    ],
    insightTitle: "AI triage insight",
    insight:
      "This example request is categorized as Account. Check the customer's details before replying.",
  },
  admin: {
    label: "Admin",
    icon: Users,
    name: "Taylor Lee",
    role: "Admin view",
    heading: "Support at a glance",
    description: "A sample overview of tickets and team activity.",
    metrics: [
      { label: "Total tickets", value: "24", icon: Ticket },
      { label: "Active agents", value: "5", icon: Users },
      { label: "Resolved", value: "18", icon: CheckCircle2 },
    ],
    tickets: [
      {
        id: "TKT-2048",
        subject: "Update my account details",
        category: "Account",
        status: "In progress",
        tone: "blue",
      },
      {
        id: "TKT-2044",
        subject: "Can't access my dashboard",
        category: "Technical",
        status: "High priority",
        tone: "rose",
      },
    ],
    insightTitle: "Team overview",
    insight:
      "Monitor ticket activity, team assignments, and resolution progress from one workspace.",
  },
};

function Demo() {
  const [activeRole, setActiveRole] = useState("customer");
  const demo = demoRoles[activeRole];

  return (
    <main className="demo-page">
      <header className="demo-header">
        <Link className="demo-brand" to="/">
          <span className="demo-brand-icon">
            <Headphones size={20} />
          </span>
          <span>AI Support</span>
        </Link>
        <Link className="demo-back-link" to="/">
          <ArrowLeft size={16} /> Back to home
        </Link>
      </header>

      <section className="demo-content">
        <div className="demo-intro">
          <span className="demo-label">
            <span className="demo-label-dot" />
            Interactive preview · Sample data · Read-only
          </span>
          <h1>Explore AI Support</h1>
          <p>
            Switch between roles to preview how customers, agents, and admins
            use the support workspace. This demo uses sample data and does not
            connect to or change real tickets.
          </p>
        </div>

        <div
          className="demo-role-picker"
          role="group"
          aria-label="Choose a demo role"
        >
          {Object.entries(demoRoles).map(([role, details]) => {
            const Icon = details.icon;

            return (
              <button
                className={`demo-role-button${activeRole === role ? " is-active" : ""}`}
                key={role}
                type="button"
                aria-pressed={activeRole === role}
                onClick={() => setActiveRole(role)}
              >
                <Icon size={17} />
                {details.label}
              </button>
            );
          })}
        </div>

        <section className="demo-workspace" aria-label={`${demo.label} demo preview`}>
          <div className="demo-workspace-header">
            <div className="demo-workspace-brand">
              <span className="demo-workspace-icon">
                <Headphones size={17} />
              </span>
              Support workspace
            </div>
            <span className="demo-readonly-badge">Preview only</span>
          </div>

          <div className="demo-workspace-body">
            <div className="demo-dashboard-heading">
              <div>
                <span className="demo-role-caption">{demo.role}</span>
                <h2>{demo.heading}</h2>
                <p>{demo.description}</p>
              </div>
              <div className="demo-profile">
                <span className="demo-profile-avatar">
                  {demo.name
                    .split(" ")
                    .map((part) => part[0])
                    .join("")}
                </span>
                <span>
                  <strong>{demo.name}</strong>
                  <small>Demo account</small>
                </span>
              </div>
            </div>

            <div className="demo-metrics">
              {demo.metrics.map(({ label, value, icon: Icon }) => (
                <article className="demo-metric-card" key={label}>
                  <span className="demo-metric-icon">
                    <Icon size={18} />
                  </span>
                  <span className="demo-metric-value">{value}</span>
                  <span className="demo-metric-label">{label}</span>
                </article>
              ))}
            </div>

            <div className="demo-lower-grid">
              <section className="demo-tickets-panel">
                <div className="demo-panel-heading">
                  <div>
                    <h3>Recent tickets</h3>
                    <p>Example requests in this demo</p>
                  </div>
                  <Ticket size={18} />
                </div>
                <div className="demo-ticket-list">
                  {demo.tickets.map((ticket) => (
                    <article className="demo-ticket-row" key={ticket.id}>
                      <span className={`demo-ticket-icon tone-${ticket.tone}`}>
                        <MessageCircle size={16} />
                      </span>
                      <div className="demo-ticket-details">
                        <strong>{ticket.subject}</strong>
                        <span>
                          {ticket.id} <span aria-hidden="true">·</span>{" "}
                          {ticket.category}
                        </span>
                      </div>
                      <span className={`demo-ticket-status tone-${ticket.tone}`}>
                        {ticket.status}
                      </span>
                    </article>
                  ))}
                </div>
              </section>

              <aside className="demo-insight-panel">
                <span className="demo-insight-icon">
                  <Bot size={19} />
                </span>
                <span className="demo-insight-kicker">Sample insight</span>
                <h3>{demo.insightTitle}</h3>
                <p>{demo.insight}</p>
                <span className="demo-insight-footnote">
                  <CheckCircle2 size={14} /> Illustrative content only
                </span>
              </aside>
            </div>
          </div>
        </section>

        <div className="demo-footer-actions">
          <span>
            Want to explore the full application with an account?
          </span>
          <Link to="/register">
            Create an account <ArrowRight size={16} />
          </Link>
        </div>
      </section>
    </main>
  );
}

export default Demo;
