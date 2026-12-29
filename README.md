# Mock screens

A clickable design mock of the app, based on the HTML prototype and on the theme
and navigation already in the Flutter app. All content is sample data. Nothing
typed into the mock is sent anywhere.

## How to view it

| What you want | Open |
|---|---|
| Try it at any device size, with Android/iOS, portrait/landscape and light/dark switches | `index.html` |
| See every screen at a glance (choose **All screens** at the top of the viewer) | `index.html` |
| Images to share or attach to tickets | `screens/` |
| One-page summary per device | `screens/overview-*.jpg` |

Double-click `index.html` to open it in a browser.

To try it on a real phone or tablet on the same Wi-Fi, run this from the project
root, then open `http://<your-computer-ip>:8000/docs/mock-screens/app.html` on the
device:

```
python3 -m http.server 8000 --bind 0.0.0.0
```

## What is covered

39 screens, exported for four device sets (156 images).

- **Getting started:** splash, language, sign in, one-time code
- **Home:** home, menu, search, notifications
- **Citizen services:** raise an issue (3 steps), issue submitted, my issues, track
  issue, meet your MP (3 steps), request received, emergency help, local updates,
  announcements
- **Student services:** jobs, internships, details, apply, application sent, N.E.S.T
  skills, my applications
- **Account:** profile, edit profile, documents, notification settings, settings,
  help, contact us, feedback, log out

## How it adapts to each device

Layouts follow the widths in `lib/core/utils/breakpoints.dart`.

| Screen width | Navigation | Layout |
|---|---|---|
| Under 600 | Bottom bar | One column |
| 600 to 1024 | Side rail | Two columns on Home; list and details side by side |
| Over 1024 | Wide side menu with labels | Same, with more room |

| Platform difference | Android | iOS |
|---|---|---|
| Back button | Arrow | "Back" with a chevron |
| Page title | Left | Centred |
| Selected tab | Pill behind the icon | Colour only |
| Moving between pages | Fade and rise | Slide from the right |
| Sign in | Google | Google and Apple |

## Design rules for building this in Flutter

- **Colours, corner sizes, spacing and animation speeds** are the values in
  `lib/core/theme`, so no new brand is introduced. `app.css` lists them at the top.
- **New colours needed:** the four status colours for issues (Submitted, Under
  Review, In Progress, Resolved). `SemanticColors.status` is the place for them.
- **Font:** Noto Sans, already bundled, including Bengali and Hindi.
- **Text:** smallest size is about 11.5px (the prototype went down to 8px). Normal,
  Large and Extra large sizes are available in Settings.
- **Tap areas:** at least 40px high, and 48px for main actions.
- **Status** always shows an icon and a word, never colour alone.
- **Animation** switches off when the device asks for reduced motion.

## Prototype problems fixed here

- The menu no longer starts open.
- A new issue now appears in My Issues and on Home, with a matching ID format.
- The numbers on Home and Profile now come from the same data.
- The Local Updates area filter works.
- The NEST button opens its page, and the bottom bar highlight follows the page.
- Sanitation and Drainage is now a category on the form.
- Filing for myself now changes the form.
- Meet Your MP says "Request received" instead of "Confirmed", because the office
  has to confirm first.
- The leftover Media and Press text is gone.

## Decisions needed

1. **Name:** the prototype says "Majumder" and the app says "Majumdar". The mock
   uses the app's spelling.
2. **Bottom tabs:** the mock follows the prototype (Home, Jobs, Internships, N.E.S.T,
   Profile). The app has Courses in place of N.E.S.T.
3. **Wording:** the mock says "issue" on screen, and the prototype mixes "issue" and
   "grievance". The app's menu says "Party Grievances".
4. **Details to confirm:** helpline number, office address, email and office hours
   are samples or placeholders. The 78% figure is also a sample.
5. **Portrait:** cropped from the app icon. Confirm it is approved for use inside
   the app.

## Not included

- **Bengali and Hindi:** the language choice is shown, but the mock stays in English.
  Long Bengali and Hindi text still needs checking on these layouts.
- **N.E.S.T tests and course screens:** these already exist in the app and are not
  redesigned. Their buttons show a short message.
- **Offline and error screens:** not mocked yet.
- **Real devices:** tested in Chrome at device sizes, not on physical phones or
  tablets.
