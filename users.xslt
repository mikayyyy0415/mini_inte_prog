<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

  <xsl:output method="html" encoding="UTF-8" indent="yes" doctype-system="about:legacy-compat"/>

  <!-- ═══════════════════════════════════════════════════
       ROOT TEMPLATE
  ════════════════════════════════════════════════════ -->
  <xsl:template match="/users">
    <html lang="en">
      <head>
        <meta charset="UTF-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
        <title>User Data Reporting System</title>
        <style>
          /* ── Reset &amp; Base ── */
          *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

          body {
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: #0f1117;
            color: #e2e8f0;
            min-height: 100vh;
            padding: 2rem 1.5rem 4rem;
          }

          /* ── Page Header ── */
          .page-header {
            text-align: center;
            margin-bottom: 2.5rem;
          }
          .page-header .badge {
            display: inline-block;
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 999px;
            padding: .25rem .85rem;
            font-size: .72rem;
            letter-spacing: .08em;
            text-transform: uppercase;
            color: #94a3b8;
            margin-bottom: .9rem;
          }
          .page-header h1 {
            font-size: 2.1rem;
            font-weight: 700;
            background: linear-gradient(135deg, #6366f1, #38bdf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: .4rem;
          }
          .page-header p {
            color: #64748b;
            font-size: .9rem;
          }

          /* ── Stats Bar ── */
          .stats {
            display: flex;
            justify-content: center;
            gap: 1.25rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
          }
          .stat-card {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 10px;
            padding: .75rem 1.4rem;
            text-align: center;
            min-width: 110px;
          }
          .stat-card .num {
            font-size: 1.5rem;
            font-weight: 700;
            color: #6366f1;
          }
          .stat-card .lbl {
            font-size: .72rem;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: .06em;
          }

          /* ── Pipeline Banner ── */
          .pipeline {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: .4rem;
            flex-wrap: wrap;
            margin-bottom: 2.5rem;
          }
          .pipe-step {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 6px;
            padding: .3rem .7rem;
            font-size: .75rem;
            font-weight: 600;
            color: #38bdf8;
          }
          .pipe-arrow { color: #475569; font-size: .8rem; }

          /* ── Table wrapper ── */
          .table-wrap {
            overflow-x: auto;
            border-radius: 14px;
            border: 1px solid #1e293b;
            box-shadow: 0 4px 32px rgba(0,0,0,.4);
          }
          table {
            width: 100%;
            border-collapse: collapse;
            font-size: .85rem;
            min-width: 900px;
          }
          thead tr {
            background: #0f172a;
          }
          thead th {
            padding: .9rem 1rem;
            text-align: left;
            font-size: .7rem;
            letter-spacing: .07em;
            text-transform: uppercase;
            color: #94a3b8;
            border-bottom: 1px solid #1e293b;
            white-space: nowrap;
          }
          tbody tr {
            background: #141920;
            transition: background .15s;
          }
          tbody tr:nth-child(even) { background: #161d27; }
          tbody tr:hover { background: #1e2940; }
          td {
            padding: .85rem 1rem;
            vertical-align: top;
            border-bottom: 1px solid #1a2233;
          }

          /* ── Cell helpers ── */
          .id-badge {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 28px; height: 28px;
            border-radius: 50%;
            background: linear-gradient(135deg,#6366f1,#8b5cf6);
            color: #fff;
            font-size: .75rem;
            font-weight: 700;
          }
          .name { font-weight: 600; color: #e2e8f0; }
          .username {
            color: #6366f1;
            font-size: .78rem;
            font-family: monospace;
          }
          a { color: #38bdf8; text-decoration: none; }
          a:hover { text-decoration: underline; }
          .city-tag {
            display: inline-block;
            background: #0f2235;
            color: #38bdf8;
            border: 1px solid #1e4060;
            border-radius: 5px;
            padding: .15rem .5rem;
            font-size: .73rem;
          }
          .company {
            font-size: .78rem;
            color: #a78bfa;
            font-weight: 600;
          }
          .catchphrase {
            font-size: .7rem;
            color: #64748b;
            font-style: italic;
            margin-top: .15rem;
          }
          .phone { font-size: .78rem; color: #94a3b8; }

          /* ── Footer ── */
          .footer {
            text-align: center;
            margin-top: 2.5rem;
            font-size: .75rem;
            color: #334155;
          }
          .footer span { color: #475569; }
        </style>
      </head>
      <body>

        <!-- Header -->
        <div class="page-header">
          <div class="badge">Systems Integration · Mini Project</div>
          <h1>User Data Reporting System</h1>
          <p>API → Python → JSON → XML → XSLT → HTML</p>
        </div>

        <!-- Stats -->
        <div class="stats">
          <div class="stat-card">
            <div class="num"><xsl:value-of select="count(user)"/></div>
            <div class="lbl">Total Users</div>
          </div>
          <div class="stat-card">
            <div class="num"><xsl:value-of select="count(user[company/companyName != ''])"/></div>
            <div class="lbl">With Company</div>
          </div>
          <div class="stat-card">
            <div class="num"><xsl:value-of select="count(user[address/city != ''])"/></div>
            <div class="lbl">Cities Mapped</div>
          </div>
        </div>

        <!-- Pipeline -->
        <div class="pipeline">
          <div class="pipe-step">API</div>
          <div class="pipe-arrow">→</div>
          <div class="pipe-step">Python</div>
          <div class="pipe-arrow">→</div>
          <div class="pipe-step">JSON</div>
          <div class="pipe-arrow">→</div>
          <div class="pipe-step">XML</div>
          <div class="pipe-arrow">→</div>
          <div class="pipe-step">XSLT</div>
          <div class="pipe-arrow">→</div>
          <div class="pipe-step">HTML ✓</div>
        </div>

        <!-- Table -->
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>#</th>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>City</th>
                <th>Website</th>
                <th>Company</th>
              </tr>
            </thead>
            <tbody>
              <xsl:apply-templates select="user"/>
            </tbody>
          </table>
        </div>

        <div class="footer">
          Data source: <span>jsonplaceholder.typicode.com/users</span> ·
          Generated via XSLT transformation
        </div>

      </body>
    </html>
  </xsl:template>

  <!-- ═══════════════════════════════════════════════════
       USER ROW TEMPLATE
  ════════════════════════════════════════════════════ -->
  <xsl:template match="user">
    <tr>
      <!-- ID -->
      <td><span class="id-badge"><xsl:value-of select="id"/></span></td>

      <!-- Name + username -->
      <td>
        <div class="name"><xsl:value-of select="name"/></div>
        <div class="username">@<xsl:value-of select="username"/></div>
      </td>

      <!-- Email -->
      <td>
        <a>
          <xsl:attribute name="href">mailto:<xsl:value-of select="email"/></xsl:attribute>
          <xsl:value-of select="email"/>
        </a>
      </td>

      <!-- Phone -->
      <td><span class="phone"><xsl:value-of select="phone"/></span></td>

      <!-- City -->
      <td><span class="city-tag"><xsl:value-of select="address/city"/></span></td>

      <!-- Website -->
      <td>
        <a target="_blank">
          <xsl:attribute name="href">https://<xsl:value-of select="website"/></xsl:attribute>
          <xsl:value-of select="website"/>
        </a>
      </td>

      <!-- Company -->
      <td>
        <div class="company"><xsl:value-of select="company/companyName"/></div>
        <div class="catchphrase"><xsl:value-of select="company/catchPhrase"/></div>
      </td>
    </tr>
  </xsl:template>

</xsl:stylesheet>
