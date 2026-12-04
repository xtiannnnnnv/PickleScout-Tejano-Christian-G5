# PickleScout
## Software Requirements Specification
### Final As-Built Release

**Version:** 1.0
**Prepared by:** Christian Tejano
**Section:** G5
**Date:** December 4, 2026
**Deployment:** [Live Render application](https://picklescout-tejano-christian-g5.onrender.com/)
**GitHub repository:** [PickleScout source repository](https://github.com/xtiannnnnnv/PickleScout-Tejano-Christian-G5)

<!-- PAGEBREAK -->

# Document Control

- **Document status:** Final, as-built system description
- **System status:** Deployed and publicly reachable at the deployment link above
- **Basis:** Implemented Django routes, models, forms, templates, automated tests, deployment configuration, and a live deployment check
- **Last verified:** December 4, 2026

# 1. Introduction

## 1.1 Purpose

This Software Requirements Specification (SRS) describes PickleScout as implemented and deployed. It records the current user-visible functions, access rules, data, operating environment, and known limitations. Functions that are not implemented are explicitly identified as future work rather than promised as current capabilities.

## 1.2 Scope

PickleScout is a browser-based community directory for discovering and sharing pickleball court listings. Visitors can browse courts and see public listing information. Registered users can maintain a profile, save favorites, contribute court listings, rate courts, and report inaccurate information. Court owners and system administrators have additional listing controls, while system administrators can view a system summary.

The deployed release does not provide court reservations, calendar booking, payment processing, or a map-based search.

## 1.3 Intended Audience

- Players and visitors using the court directory
- Court owners or administrators maintaining listings
- System administrators overseeing accounts, listings, and submitted reports
- Developers, testers, and project evaluators

## 1.4 Definitions

- **Court listing:** A user-submitted record describing a pickleball venue.
- **Favorite:** A court saved by a signed-in user for later viewing.
- **Review:** A signed-in user's 1-to-10 rating and optional comment for a court.
- **Report:** A signed-in user's notice that a court listing may be inaccurate or outdated.
- **Player:** The default role assigned to a newly registered account.
- **Court Admin:** A role that receives the administrative dashboard experience.
- **System Admin:** A role with access to the in-app system summary and broader listing controls.

# 2. Overall Description

## 2.1 Product Perspective

PickleScout is a server-rendered web application. Django handles pages, sessions, forms, and application data. The deployed application runs on Render and stores relational application data in the Supabase-managed PostgreSQL database. Static assets are collected for deployment and served through WhiteNoise.

## 2.2 User Classes

- **Visitor:** Can view the landing page, active court list, and court detail pages. A visitor must sign in to use protected actions.
- **Player:** Can register, sign in, manage their profile, save favorites, submit court listings, reviews, and reports.
- **Court Admin:** Receives an administrative dashboard and can manage listings they own.
- **System Admin:** Can access the system panel, view users and pending reports, and manage listings beyond their own. Administrative data-management screens are also available through Django Admin to authorized staff accounts.

Registration does not let a user select an elevated role; new accounts receive the Player role.

## 2.3 Operating Environment

- A modern web browser with an internet connection
- Public production URL served over HTTPS
- Render-hosted Django application using Gunicorn
- Supabase-hosted PostgreSQL database
- Responsive page layout for common desktop and mobile viewport sizes

## 2.4 Assumptions and Constraints

- Court information and player contributions are community supplied.
- The default city for new court listings is Cebu.
- Search is text and filter based; the current interface does not use a map or device location.
- Uploaded profile and court images use the application's local media storage. Durable object storage is not configured, so image persistence across hosting redeploys is not guaranteed.
- No formal load, availability, or response-time service level has been specified or benchmarked.

# 3. Functional Requirements

## 3.1 Public Court Discovery

- **FR-001 - Landing page:** The system shall show a public introduction, links to registration and court browsing, and summary counts or featured active listings when available.
- **FR-002 - Browse courts:** A visitor shall be able to view active court listings without creating an account.
- **FR-003 - Search and filter:** A visitor shall be able to filter listings by text matching the court name or address, facility type, surface type, maximum rental price, minimum overall rating, and selected review topics.
- **FR-004 - Court details:** A visitor shall be able to open a court detail page and see available listing details, listing rating and topics, player ratings, and reviews.
- **FR-005 - Public contact protection:** Anonymous visitors shall not be shown private contact details on the court detail page.

## 3.2 Accounts and Profiles

- **FR-006 - Registration:** A visitor shall be able to register with a username, email address, name, and password. A new account shall receive the Player role.
- **FR-007 - Sign-in and sign-out:** A registered user shall be able to sign in and end their authenticated session.
- **FR-008 - Protected pages:** The system shall require authentication for dashboards, profile pages, court submission, favorites, reviews, and reports.
- **FR-009 - Profile management:** A signed-in user shall be able to view and update their name, email, contact number, DUPR rating, social profile links, and profile photo.
- **FR-010 - Profile validation:** The system shall reject invalid social profile URLs and duplicate email addresses where the form requires a unique email.

## 3.3 Court Listing Management

- **FR-011 - Create listing:** A signed-in user shall be able to submit a court listing with the fields exposed by the current form: name, address, description, facility type, surface type, court count, review topics, overall rating, website, rental price, and photo.
- **FR-012 - Listing validation:** The system shall reject duplicate court names and addresses without regard to letter case. Overall listing ratings shall be between 1 and 10 when supplied.
- **FR-013 - Edit listing:** A listing owner or system administrator shall be able to edit a listing. Other users shall not be able to change it through a direct URL.
- **FR-014 - Remove listing:** A listing owner or system administrator shall be able to deactivate a listing. Deactivated listings shall no longer appear in active public browsing.

## 3.4 Favorites, Reviews, and Reports

- **FR-015 - Favorites:** A signed-in user shall be able to add or remove a court from their favorites and view their saved courts.
- **FR-016 - Court rating:** A signed-in user shall be able to submit one rating per court, using a score from 1 to 10 and an optional comment.
- **FR-017 - Review maintenance:** A user shall be able to update or delete their own review. The court detail page shall show available player reviews and an average rating.
- **FR-018 - Report listing:** A signed-in user shall be able to submit a reason that a court listing is inaccurate or outdated. A new report shall begin with Pending status.
- **FR-019 - Review reports:** System administrators shall be able to see pending reports in the in-app admin panel. Authorized staff can manage report records and status through Django Admin.

## 3.5 Dashboards and Administration

- **FR-020 - Role dashboard:** A signed-in user shall see a dashboard appropriate to their role, including court and user summaries, recent courts, and their favorite count as applicable.
- **FR-021 - System panel:** A system administrator shall be able to view user and court counts, user listings, role summaries, and pending reports. Users without the system administrator role shall be denied access.

# 4. External Interface Requirements

## 4.1 User Interface

The system provides responsive HTML pages for the landing page, account registration and login, court search and details, listing forms, favorites, reviews, reports, profiles, dashboards, and administration. Form validation errors and success or failure messages are shown in the page interface.

## 4.2 Software and Data Interfaces

- Django reads the database connection from the `DATABASE_URL` environment variable.
- The deployed database is the Supabase-managed PostgreSQL instance configured by that URI.
- Static assets are collected during the production build and served using WhiteNoise.
- The application has no public JSON API in the current release.

# 5. Data Requirements

- **User:** Username, email, name, password credentials, role, contact number, DUPR rating, city, social links, and optional profile photo.
- **Court:** Name, description, address and city, facility and surface types, number of courts, rental price, overall rating and review topics, optional website and photo, owner, active state, and timestamps.
- **Court review:** Court, user, rating from 1 to 10, optional comment, and timestamps. A user may have at most one review for a court.
- **Favorite:** User, court, and date added. A user may not favorite the same court more than once.
- **Court report:** Court, reporting user, reason, status, optional administrator notes, and timestamps.

# 6. Non-Functional Requirements

- **NFR-001 - Transport security:** Production pages shall be served over HTTPS. Production settings enable HTTPS redirection and secure session and CSRF cookies.
- **NFR-002 - Authentication and authorization:** Protected actions shall require a signed-in account; listing changes shall be limited to the owner or system administrator as specified above.
- **NFR-003 - Request protection:** State-changing forms shall use Django CSRF protection.
- **NFR-004 - Data integrity:** Ratings shall remain within the defined 1-to-10 range; duplicate court name/address pairs, duplicate user/court reviews, and duplicate favorites shall be prevented.
- **NFR-005 - Secret handling:** Production secret keys and database credentials shall be supplied through the hosting environment, not committed in source control.
- **NFR-006 - Static delivery:** A production build shall collect static assets and make them available through the configured static-file service.
- **NFR-007 - Usability:** Pages shall adapt to common desktop and mobile viewport widths and provide clear feedback for invalid form submissions.

# 7. User Scenarios and Acceptance Criteria

## 7.1 Discover a Court

**Given** a visitor has not signed in, **when** they open the landing page and browse or filter courts, **then** they can view active listings and details without accessing protected actions.

## 7.2 Create an Account and Save a Favorite

**Given** a visitor provides valid registration details, **when** they submit the registration form and sign in, **then** their account is created with the Player role and they can save a court to their favorites.

## 7.3 Submit and Update a Review

**Given** a signed-in user opens an active court, **when** they submit a rating from 1 to 10 with or without a comment, **then** the review is displayed on the court page. Updating it shall not create a second review for the same user and court.

## 7.4 Manage a Listing

**Given** a user owns a court listing, **when** they edit or deactivate it, **then** the changes are saved. A different non-administrator user attempting the same operation shall not change the listing.

## 7.5 Review a Report

**Given** a signed-in user submits a report about a court, **when** a system administrator opens the system panel, **then** the pending report is visible with its court, reporter, reason, and date.

## 7.6 Verified Release Criteria

- The public deployment URL returns the PickleScout landing page over HTTPS.
- The current automated Django test suite passes.
- The application connects to the configured Supabase PostgreSQL database.
- No pending Django migrations remain on the deployed database.

# 8. Implemented Features and Future Work

The following capabilities are implemented in the deployed release: public court discovery and filtering, Django account registration and session login, profile editing, court listing submission and owner/admin controls, favorites, player ratings and comments, court reports, role-specific dashboards, and an administrator summary.

The following are **not implemented in the current release** and are future work:

- Court booking, reservations, availability calendars, or matchmaking
- Online payments or booking fees
- Map-based or device-location search
- Email verification, social sign-in, or a dedicated password-reset flow
- In-app report resolution workflow; reports can be managed through Django Admin
- Persistent cloud object storage for profile and court photos
- Formal performance, accessibility, or availability benchmarks

# 9. Deployment and Verification Record

- **Live deployment:** [https://picklescout-tejano-christian-g5.onrender.com/](https://picklescout-tejano-christian-g5.onrender.com/)
- **Source repository:** [https://github.com/xtiannnnnnv/PickleScout-Tejano-Christian-G5](https://github.com/xtiannnnnnv/PickleScout-Tejano-Christian-G5)
- The public landing page was reachable when checked on December 4, 2026.
- The 22 automated Django tests passed using a temporary SQLite test database.
- The configured Supabase PostgreSQL connection succeeded, and migration inspection found no pending Django migrations.
