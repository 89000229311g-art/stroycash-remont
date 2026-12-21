# Five object pages from published galleries

This release creates independent pages for five already-published apartment galleries and links them from the two existing gallery pages. It adds their canonical URLs to the existing sitemap. All 50 source images and their captions remain unchanged. No images, forms, trackers, legal documents, Nginx or CRM configuration are installed or changed.

Source gallery and sitemap bodies match deployed bytes at baseline 88615d2. Each new page preserves the case-specific title, photograph set and caption descriptions. Unknown project budgets, dates, guarantees and client identity are omitted. Each page has individual canonical metadata, matching WebPage/ImageGallery/BreadcrumbList JSON-LD, the existing brand and verified business contacts.

The manifest pins exact before/after hashes. Apply only those eight files, retaining existing ownership and modes. Preserve originals in a private server release directory. Rollback must guard all after hashes, restore the three old files and remove only the five new matching source files. No service restart is needed. Old gallery URLs and fragment anchors remain available.
