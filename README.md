[![Netlify Status](https://api.netlify.com/api/v1/badges/75350ee7-804a-4cb7-9ac6-3ce0e37eb43b/deploy-status)](https://app.netlify.com/projects/test-hs3/deploys)

# The main website for hs3.pl

## Introduction

Uses [Hugo](https://gohugo.io/) static website generator.

Originally developed from [coHub Hugo](https://github.com/StaticMania/hugo-cohub) theme. 
Later, the submodue dependency was removed, as coHub theme is no longer in active development.

## In order to run the website locally

- Install Hugo extended edition: https://gohugo.io/installation/ and Node.js 22: https://nodejs.org/
- (Fork &) clone repo
- Run `npm install`, then `npm run build:css` to generate CSS from the Sass sources.
- `hugo serve`
- Go to http://localhost:1313/

Also read the [I18n notes](docs/i18n.md) and the [calendar/event notes](docs/calendar.md).

## Repository structure

- `.github/` - GitHub Actions workflows.
- `assets/` - Source JavaScript and Sass; `npm run build:css` compiles Sass before Hugo builds the site.
- `automation/` - Python tools for maintaining site data; see each tool's README.
- `content/` - Website pages and posts, organized by language and section.
- `data/` - Structured data used by page templates.
- `docs/` - Detailed technical notes and documentation.
- `i18n/` - Translations for text used in templates.
- `layouts/` - Hugo page templates, partials, and shortcodes.
- `static/` - Website's static files, including generated CSS, images, vendor libraries, and CMS files.

## To contribute

There are 2 main ways of contributing to the website.

1. Create a PR with proposed changes from your fork of the repository.
2. If you want to make a contribution in the ["projekty"](https://hs3.pl/projekty/) or ["zasoby"](https://hs3.pl/zasoby/) subpage, you can do so via [Decap CMS GUI](https://decapcms.org/). Go to https://hs3.pl/admin, create a personal account and add your contribution.

Both ways of contribution require a review from the website's maintainers before the changes can be integrated.

Be mindful that no matter where you access Decap CMS - whether running locally, or in your published site - it will always fetch and commit files in the hosted repository. You can read more about it [here](https://decapcms.org/docs/configuration-options/).
