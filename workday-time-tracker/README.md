# Workday Time Tracker (2026)

## Live Demo

[Open Workday Time Tracker](https://przebisnieg.github.io/Personal-Software-Projects/workday-time-tracker/index.html)

A personal web application designed to track working hours, monitor daily progress, and organize work-related activities.

The application combines a real-time work timer, visual progress indicators, meeting tracking, and work history in a single interface.

It was developed as a practical tool for managing a working day and tracking time without requiring an external service or user account.

## Project Background

This project was created in 2026 to provide a simple and customizable way to monitor working hours throughout the day.

The main goal was to visualize how much time had already been spent at work, how much remained until the planned end of the working day, and how working time was distributed across smaller intervals.

The application was later expanded with an independent meeting timer, work history, statistics, and customizable visual themes.

## Features

- **Real-time work timer** — display elapsed working time based on the selected starting hour.
- **Remaining time calculation** — calculate how much time remains until the planned end of the working day.
- **Custom work duration** — set the expected number of working hours.
- **Visual progress bar** — track progress toward completing the planned working day.
- **Work intervals** — divide the day into 30-minute or 60-minute blocks and mark completed intervals.
- **Meeting tracking** — register meetings with individual start and end times.
- **Meeting intervals** — use configurable time segments for tracking meetings.
- **Work history** — review previously saved working days.
- **Weekly and monthly summaries** — display planned hours, number of recorded days, and average hours per day.
- **Local data storage** — preserve work records and preferences using browser localStorage.
- **Customizable themes** — choose between Floral, Black & White, Pastel, Ocean, and Classic visual styles.
- **Responsive interface** — adapt the layout to desktop and smaller screens.

## Technologies

- HTML5
- CSS3
- JavaScript (Vanilla JS)
- Web Storage API (localStorage)

## How It Works

The user enters their starting time and planned working duration.

The application calculates elapsed time using the device's current time and displays the remaining time and overall daily progress.

Working time can be divided into smaller intervals, allowing the user to mark individual blocks as completed.

A separate meeting tracking section allows meetings to be recorded independently of the main work timer.

Saved working days are used to generate weekly and monthly summaries.

All information is stored locally in the browser without requiring a backend or external database.

## Data Storage and Limitations

The application uses localStorage to save working hours, meeting records, and interface preferences.

Data remains associated with the browser and device where it was created.

**Limitations:**

- No user authentication or cloud synchronization.
- Data is not automatically shared between devices.
- Clearing browser storage may permanently remove saved records.
- The timer depends on the device's local date and time.
- The application is intended for personal time tracking rather than official attendance or payroll reporting.

## Language

The application interface is in **Polish**, as the project was originally developed for personal use.

Project documentation is provided in English.

## Running the Project

1. Download or clone the repository.
2. Open `index.html` in a modern web browser.
3. Enter the starting time and planned working duration.
4. Save the working day to begin tracking.
5. Use the work intervals, meeting tracker, and history sections as needed.

No backend, installation, or additional packages are required.

## Project Status

**2026 — Personal productivity application.**

The project was developed as a practical tool for tracking working hours and organizing daily work activities.

It combines time calculations, interactive progress tracking, browser-based data persistence, and customizable user interface themes.

Possible future improvements include exporting work history, synchronizing data between devices, and expanding reporting functionality.

This project was developed with the assistance of AI tools.
