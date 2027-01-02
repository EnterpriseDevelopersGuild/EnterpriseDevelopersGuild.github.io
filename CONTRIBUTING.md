# Contributing

Were you there? The Enterprise Developers Guild met from 1998 to 2020, and this archive still has gaps. The people who spoke, sponsored, volunteered, or just came for the pizza are the best way to fill them.

You don't need to know Git or write code. Opening an issue is enough.

## What helps most

- **Missing descriptions.** Many early meetings have only a title and a speaker. A sentence or two about what was covered is a real improvement.
- **Missing or misspelled names** of speakers and sponsors.
- **Wrong dates or titles.**
- **Slides, recordings, or photos** from a meeting or a Carolina Code Camp.
- **Meetings we don't have at all.** The [Archive](https://developersguild.org/archive/) lists every post by year.

Not sure of a detail? Send it anyway and say so. "I think this was the spring of 2001" is useful.

## Open an issue

[Open an issue](https://github.com/EnterpriseDevelopersGuild/EnterpriseDevelopersGuild.github.io/issues/new) and include:

1. The meeting's date, or a link to its post
2. What should be added or changed
3. How you know: a link, an old email or flyer, or simply "I was there"

You need a free GitHub account. Issues are public, so please leave out phone numbers, email addresses, and other private details, yours or anyone else's.

## Share slides, photos, or a recording

- **Slides and photos:** attach them to an issue. Please don't send photos that show children's faces.
- **Recordings:** don't upload the video. Tell us what you have, or link to it if it's already online.

Please share only what you made or have permission to share, and tell us who to credit. See [Rights](README.md#rights) for how material in the archive is treated.

## Edit a post yourself

If you're comfortable with GitHub, you can send the change as a pull request:

1. Find the post in [`_posts/`](_posts). File names start with the meeting date, such as `2000-08-08-august-meeting-secure-personal-internet-access.md`.
2. Select the pencil icon to edit it. GitHub makes a copy for you to work in.
3. Describe what you changed and how you know, then open a pull request.

### How a meeting post is set up

```markdown
---
title: "June Meeting: Guild Web Site and ASP.NET Starter Kits"
date: 2003-06-10 18:00:00 -0400
categories:
  - "Meetings"
tags:
  - "Dan Thyer"
  - "Mark Wilson"
meeting:
  date: "2003-06-10"
  speakers:
    - "Dan Thyer"
    - "Mark Wilson"
---

Dan Thyer and Mark Wilson of InfoVision will demonstrate our new web site and discuss the ASP.NET Starter Kits.
```

- **`meeting`** fills in the green bar at the top of the post. Add `sponsor: "Name"` below the speakers if there was one. Leave out anything you don't know.
- **`tags`** lists the same speakers and sponsor, so readers can find their other meetings.
- **The file name, title, and date** set the page's address or its place in the Archive. Please don't rename existing files, or old links will break.
- **Links to slides or a recording** go on their own line: `**Downloads:** [Slides](address) \| [Recording](address)`

### Keep the original voice

Posts are historical records. Please fix facts and fill gaps, but leave the original wording alone, even where it's dated. If you're adding a memory rather than original text, say so in the post, for example: *Added from a member's recollection.*

## What happens next

- GitHub builds the site and checks that every internal link and image works. If it's your first contribution, a maintainer may need to start that check.
- A maintainer reads the change and may ask a question or two.
- Once it's merged, it's on the site within a few minutes.

This is a volunteer-run archive of a group that has closed, so a reply may take a while. Thank you for helping to keep its history.
