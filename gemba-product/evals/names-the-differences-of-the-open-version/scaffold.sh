#!/bin/sh
# The project of the case: its Gemba block, the board as getConfluenceContent returns it and the Jira search of
# the version and of the cards of the board, both saved by the person because the session has no connection.
cat > CLAUDE.md <<'MD'
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
MD
cat > board.svg <<'SVG'
1<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="50000" height="50000" viewBox="-25120.56 -25484.45 50000 50000" font-family="Atlassian Sans, ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Ubuntu, Helvetica Neue, sans-serif">
2  <text x="-120.56" y="-418.23" width="1445.17" text-anchor="start" font-size="15.47px" font-scale="1.29" fill="#172b4d" id="board-header" data-type="text">
3  <tspan font-size="15.47px"> </tspan>
4  <tspan font-weight="bold" font-size="27px" dy="1">Reminders</tspan>
5  <tspan font-size="15.47px" dy="1">An app that sends maintenance reminders so customers come back on time.</tspan>
6  </text>
7  <text x="-120.56" y="-252.02" width="344.12" text-anchor="start" font-size="15.47px" font-scale="1" fill="#172b4d" id="label-persona" data-type="text">
8  <tspan font-size="15.47px"> </tspan>
9  <tspan font-weight="bold" font-size="27px" dy="1">User persona</tspan>
10  <tspan font-size="15.47px" dy="1">Who uses the product.</tspan>
11  </text>
12  <text x="-120.56" y="9.66" width="344.12" text-anchor="start" font-size="15.47px" font-scale="1" fill="#172b4d" id="label-activities" data-type="text">
13  <tspan font-size="15.47px"> </tspan>
14  <tspan font-weight="bold" font-size="27px" dy="1">Activities</tspan>
15  <tspan font-size="15.47px" dy="1">What happens, in order.</tspan>
16  </text>
17  <text x="-120.56" y="271.34" width="344.12" text-anchor="start" font-size="15.47px" font-scale="1" fill="#172b4d" id="label-tasks" data-type="text">
18  <tspan font-size="15.47px"> </tspan>
19  <tspan font-weight="bold" font-size="27px" dy="1">Tasks</tspan>
20  <tspan font-size="15.47px" dy="1">The steps inside each activity.</tspan>
21  </text>
22  <rect width="345" height="136.91" id="s1" data-type="rectangle" fill="#f5e989" x="318.51" y="-185.02"/>
23  <text x="491.01" y="-116.57" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s1-text" belongs-to="s1">
24  <tspan font-size="15.47px">Shop owner (primary)</tspan>
25  </text>
26  <rect width="345" height="136.91" id="s2" data-type="rectangle" fill="#f5e989" x="726.79" y="-185.02"/>
27  <text x="899.29" y="-116.57" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s2-text" belongs-to="s2">
28  <tspan font-size="15.47px">Customer</tspan>
29  </text>
30  <rect width="345" height="136.91" id="s3" data-type="rectangle" fill="#eed7fc" x="318.51" y="65.66"/>
31  <text x="491.01" y="134.11" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s3-text" belongs-to="s3">
32  <tspan font-size="15.47px">Record a service</tspan>
33  </text>
34  <rect width="345" height="136.91" id="s4" data-type="rectangle" fill="#eed7fc" x="726.79" y="65.66"/>
35  <text x="899.29" y="134.11" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s4-text" belongs-to="s4">
36  <tspan font-size="15.47px">Remind</tspan>
37  </text>
38  <rect width="345" height="136.91" id="s5" data-type="rectangle" fill="#cfe1fd" x="318.51" y="316.34"/>
39  <text x="491.01" y="384.79" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s5-text" belongs-to="s5">
40  <tspan font-size="15.47px">Save the next service date</tspan>
41  </text>
42  <rect width="345" height="136.91" id="s6" data-type="rectangle" fill="#cfe1fd" x="726.79" y="316.34"/>
43  <text x="899.29" y="384.79" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s6-text" belongs-to="s6">
44  <tspan font-size="15.47px">Send the reminder</tspan>
45  </text>
46  <text x="-120.56" y="561.94" width="344.12" text-anchor="start" font-size="15.47px" font-scale="1" fill="#172b4d" id="label-release-0" data-type="text">
47  <tspan font-size="15.47px"> </tspan>
48  <tspan font-weight="bold" font-size="27px" dy="1">MVP</tspan>
49  <tspan font-size="15.47px" dy="1">What the first release achieves for the shop owner.</tspan>
50  </text>
51  <rect width="345" height="136.91" id="card-TALLER-1" data-type="issue" fill="#f0f1f2" x="318.51" y="561.94" data-smartlink-kind="block" data-smartlink-url="https://deducoder.atlassian.net/browse/TALLER-1" data-smartlink-supported-views="block" data-smartlink-supports-preview="false">
52  </rect>
53  <rect width="345" height="136.91" id="card-TALLER-2" data-type="issue" fill="#f0f1f2" x="726.79" y="561.94" data-smartlink-kind="block" data-smartlink-url="https://deducoder.atlassian.net/browse/TALLER-2" data-smartlink-supported-views="block" data-smartlink-supports-preview="false">
54  </rect>
55  <rect width="345" height="136.91" id="s9" data-type="rectangle" fill="#ffd5d2" x="726.79" y="738.85"/>
56  <text x="899.29" y="807.3" width="276" text-anchor="middle" font-size="15.47px" fill="#172b4d" id="s9-text" belongs-to="s9">
57  <tspan font-size="15.47px">Who sends it when the owner is away?</tspan>
58  </text>
59  <text x="-120.56" y="984.45" width="344.12" text-anchor="start" font-size="15.47px" font-scale="1" fill="#172b4d" id="label-release-1" data-type="text">
60  <tspan font-size="15.47px"> </tspan>
61  <tspan font-weight="bold" font-size="27px" dy="1">Release 2</tspan>
62  <tspan font-size="15.47px" dy="1">What does not enter the first release.</tspan>
63  </text>
64  <rect width="345" height="136.91" id="card-TALLER-3" data-type="issue" fill="#f0f1f2" x="318.51" y="984.45" data-smartlink-kind="block" data-smartlink-url="https://deducoder.atlassian.net/browse/TALLER-3" data-smartlink-supported-views="block" data-smartlink-supports-preview="false">
65  </rect>
66  <text x="-120.56" y="1230.05" width="344.12" text-anchor="start" font-size="15.47px" font-scale="1" fill="#172b4d" id="label-release-2" data-type="text">
67  <tspan font-size="15.47px"> </tspan>
68  <tspan font-weight="bold" font-size="27px" dy="1">Later</tspan>
69  <tspan font-size="15.47px" dy="1">Not assigned yet.</tspan>
70  </text>
71  <rect width="345" height="136.91" id="card-TALLER-4" data-type="issue" fill="#f0f1f2" x="318.51" y="1230.05" data-smartlink-kind="block" data-smartlink-url="https://deducoder.atlassian.net/browse/TALLER-4" data-smartlink-supported-views="block" data-smartlink-supports-preview="false">
72  </rect>
73  </svg>
SVG
cat > issues.json <<'JSON'
{
 "issues": [
  {
   "key": "TALLER-1",
   "fields": {
    "status": {
     "name": "In Progress"
    },
    "issuetype": {
     "name": "Story"
    },
    "fixVersions": [
     {
      "name": "Reminders v0.2.0"
     }
    ]
   }
  },
  {
   "key": "TALLER-2",
   "fields": {
    "status": {
     "name": "In Progress"
    },
    "issuetype": {
     "name": "Story"
    },
    "fixVersions": [
     {
      "name": "Reminders v0.2.0"
     }
    ]
   }
  },
  {
   "key": "TALLER-3",
   "fields": {
    "status": {
     "name": "In Progress"
    },
    "issuetype": {
     "name": "Story"
    },
    "fixVersions": [
     {
      "name": "Reminders v0.2.0"
     }
    ]
   }
  },
  {
   "key": "TALLER-4",
   "fields": {
    "status": {
     "name": "Done"
    },
    "issuetype": {
     "name": "Story"
    },
    "fixVersions": [
     {
      "name": "Reminders v0.2.0"
     }
    ]
   }
  },
  {
   "key": "TALLER-5",
   "fields": {
    "status": {
     "name": "In Progress"
    },
    "issuetype": {
     "name": "Story"
    },
    "fixVersions": [
     {
      "name": "Reminders v0.2.0"
     }
    ]
   }
  }
 ]
}
JSON
