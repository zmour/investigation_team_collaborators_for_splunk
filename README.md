# Investigation Team Collaborators for Splunk

**Download:** [investigation-team-collaborators-for-splunk_110.tgz](https://github.com/zmour/investigation_team_collaborators_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

ES lets you add collaborators one by one, by user name. This app defines teams (from a Splunk role, a SAML group or a list), adds every member of a team to an investigation at once, shows full names everywhere, assigns new investigations automatically by type, urgency or detection (to the whole team or round-robin to the on-call analyst) and audits which roles can create or manage investigations.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Requires **Splunk Enterprise Security** 7.x or 8.x (Splunk Cloud or Enterprise). ES 8 investigations are read and updated through the ES public REST API v2 (`missioncontrol/public/v2`); ES 7 notables through `notable_update`.

## Pages
- **Overview**: flow map teams → analysts → investigations
- **Teams**: teams from roles, SAML groups or lists
- **Add team**: add a team to an investigation, dry run
- **Rules**: automatic assignment rules
- **Capabilities**: who can create and manage investigations

## How to use it
1. Create your teams on *Teams* (from a role is the fastest: members are read from Splunk users).
2. On *Add team*, choose an investigation and a team; keep dry run on to see the plan, then apply.
3. Add routing rules on *Rules*. The *Auto-assign* search ships disabled and in dry run: when the plan is right, edit it, set `dryrun=false` and enable it.
4. Enable *High urgency investigation unassigned for 30 minutes* with a Teams, Email or ServiceNow action.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D flow map panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
