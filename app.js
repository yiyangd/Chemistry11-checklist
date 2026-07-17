(function () {
  "use strict";

  const STORAGE_KEY = "hebden-chemistry-11-progress-v1";
  const checkboxes = Array.from(document.querySelectorAll(".kp-checkbox"));
  const units = Array.from(document.querySelectorAll(".unit"));
  const toggleButtons = Array.from(document.querySelectorAll(".collapse-toggle"));
  const searchInput = document.getElementById("search-input");
  const clearSearchButton = document.getElementById("clear-search");
  const searchStatus = document.getElementById("search-status");
  const noResults = document.getElementById("no-results");
  const fullCourseSummary = document.getElementById("full-course-summary");
  const howToUse = document.getElementById("how-to-use-this-checklist");
  const navToggle = document.getElementById("nav-toggle");
  const navigation = document.getElementById("course-navigation");
  const backToTop = document.getElementById("back-to-top");
  let searchExpansionSnapshot = null;

  function setExpanded(button, expanded) {
    const target = document.getElementById(button.getAttribute("aria-controls"));
    if (!target) return;
    button.setAttribute("aria-expanded", String(expanded));
    target.hidden = !expanded;
  }

  function captureExpansion() {
    return new Map(
      toggleButtons.map((button) => [
        button.getAttribute("aria-controls"),
        button.getAttribute("aria-expanded") === "true"
      ])
    );
  }

  function restoreExpansion(snapshot) {
    if (!snapshot) return;
    toggleButtons.forEach((button) => {
      const key = button.getAttribute("aria-controls");
      if (snapshot.has(key)) setExpanded(button, snapshot.get(key));
    });
  }

  toggleButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const nextState = button.getAttribute("aria-expanded") !== "true";
      setExpanded(button, nextState);
      if (searchExpansionSnapshot) {
        searchExpansionSnapshot.set(button.getAttribute("aria-controls"), nextState);
      }
    });
  });

  function safeLoadProgress() {
    try {
      const saved = window.localStorage.getItem(STORAGE_KEY);
      if (!saved) return new Set();
      const parsed = JSON.parse(saved);
      return new Set(Array.isArray(parsed.checked) ? parsed.checked : []);
    } catch (_error) {
      return new Set();
    }
  }

  function safeSaveProgress() {
    try {
      const checked = checkboxes.filter((checkbox) => checkbox.checked).map((checkbox) => checkbox.id);
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify({ version: 1, checked }));
      return true;
    } catch (_error) {
      return false;
    }
  }

  function updateProgress() {
    const checkedCount = checkboxes.filter((checkbox) => checkbox.checked).length;
    const total = checkboxes.length;
    const percent = total ? Math.round((checkedCount / total) * 100) : 0;
    const overallText = document.getElementById("overall-progress-text");
    const overallBar = document.getElementById("overall-progress-bar");
    overallText.textContent = `${checkedCount} of ${total} complete (${percent}%)`;
    overallBar.setAttribute("aria-valuenow", String(checkedCount));
    overallBar.querySelector("span").style.width = `${percent}%`;

    units.forEach((unit) => {
      const unitCheckboxes = Array.from(unit.querySelectorAll(".kp-checkbox"));
      const unitChecked = unitCheckboxes.filter((checkbox) => checkbox.checked).length;
      const unitPercent = unitCheckboxes.length
        ? Math.round((unitChecked / unitCheckboxes.length) * 100)
        : 0;
      unit.querySelector(".unit-progress-text").textContent =
        `${unitChecked} of ${unitCheckboxes.length} complete (${unitPercent}%)`;
      unit.querySelector(".mini-progress > span").style.width = `${unitPercent}%`;
    });
  }

  const savedIds = safeLoadProgress();
  checkboxes.forEach((checkbox) => {
    checkbox.checked = savedIds.has(checkbox.id);
    checkbox.addEventListener("change", () => {
      safeSaveProgress();
      updateProgress();
    });
  });
  updateProgress();

  document.getElementById("reset-progress").addEventListener("click", () => {
    const confirmed = window.confirm(
      `Reset all ${checkboxes.length} checklist items? This removes saved progress from this browser.`
    );
    if (!confirmed) return;
    checkboxes.forEach((checkbox) => {
      checkbox.checked = false;
    });
    try {
      window.localStorage.removeItem(STORAGE_KEY);
    } catch (_error) {
      // The visible state is still reset when browser storage is unavailable.
    }
    updateProgress();
  });

  function normalize(value) {
    return value.toLocaleLowerCase().replace(/\s+/g, " ").trim();
  }

  function textMatches(element, query) {
    return normalize(element.textContent).includes(query);
  }

  function setSearchHidden(element, hidden) {
    element.classList.toggle("is-search-hidden", hidden);
  }

  function showAllSectionContent(section) {
    Array.from(section.querySelectorAll(".subsection, .kp-item")).forEach((element) => {
      setSearchHidden(element, false);
    });
  }

  function applySearch() {
    const query = normalize(searchInput.value);
    clearSearchButton.disabled = !query;

    if (!query) {
      document.querySelectorAll(".is-search-hidden").forEach((element) => {
        element.classList.remove("is-search-hidden");
      });
      restoreExpansion(searchExpansionSnapshot);
      searchExpansionSnapshot = null;
      searchStatus.textContent = "";
      noResults.hidden = true;
      return;
    }

    if (!searchExpansionSnapshot) searchExpansionSnapshot = captureExpansion();

    let visibleItems = 0;
    let visibleUnits = 0;

    units.forEach((unit) => {
      const unitTitleMatch = normalize(unit.dataset.title).includes(query);
      let unitHasMatch = unitTitleMatch;
      let unitVisibleItems = 0;
      const sections = Array.from(unit.querySelectorAll(":scope > .unit-content > .course-section"));

      sections.forEach((section) => {
        const sectionTitleMatch = normalize(section.dataset.title).includes(query);
        const directItems = Array.from(
          section.querySelectorAll(":scope > .section-content > .kp-item")
        );
        const subsections = Array.from(
          section.querySelectorAll(":scope > .section-content > .subsection")
        );
        let sectionVisibleItems = 0;

        if (unitTitleMatch || sectionTitleMatch) {
          showAllSectionContent(section);
          sectionVisibleItems = section.querySelectorAll(".kp-item").length;
        } else {
          directItems.forEach((item) => {
            const matches = textMatches(item, query);
            setSearchHidden(item, !matches);
            if (matches) sectionVisibleItems += 1;
          });

          subsections.forEach((subsection) => {
            const subsectionTitleMatch = normalize(subsection.dataset.title).includes(query);
            const subsectionItems = Array.from(subsection.querySelectorAll(":scope > .kp-item"));
            let subsectionVisibleItems = 0;
            subsectionItems.forEach((item) => {
              const matches = subsectionTitleMatch || textMatches(item, query);
              setSearchHidden(item, !matches);
              if (matches) subsectionVisibleItems += 1;
            });
            setSearchHidden(subsection, !subsectionTitleMatch && subsectionVisibleItems === 0);
            sectionVisibleItems += subsectionVisibleItems;
          });
        }

        const sectionHasMatch = sectionTitleMatch || sectionVisibleItems > 0;
        setSearchHidden(section, !unitTitleMatch && !sectionHasMatch);
        if (unitTitleMatch || sectionHasMatch) {
          const toggle = section.querySelector(":scope > .section-header .section-toggle");
          setExpanded(toggle, true);
          unitHasMatch = true;
          unitVisibleItems += sectionVisibleItems;
        }
      });

      const unitSummary = unit.querySelector(":scope > .unit-content > .academic-summary");
      setSearchHidden(unitSummary, !unitTitleMatch);
      setSearchHidden(unit, !unitHasMatch);
      if (unitHasMatch) {
        setExpanded(unit.querySelector(":scope > .unit-header .unit-toggle"), true);
        visibleUnits += 1;
        visibleItems += unitVisibleItems;
      }
    });

    const introMatch = textMatches(howToUse, query);
    const fullSummaryMatch = textMatches(fullCourseSummary, query);
    setSearchHidden(howToUse, !introMatch);
    setSearchHidden(fullCourseSummary, !fullSummaryMatch);

    const anythingVisible = visibleUnits > 0 || introMatch || fullSummaryMatch;
    noResults.hidden = anythingVisible;
    searchStatus.textContent = anythingVisible
      ? `${visibleItems} checklist item${visibleItems === 1 ? "" : "s"} shown in ${visibleUnits} Unit${visibleUnits === 1 ? "" : "s"}.`
      : "No matches.";
  }

  searchInput.addEventListener("input", applySearch);
  clearSearchButton.addEventListener("click", () => {
    searchInput.value = "";
    applySearch();
    searchInput.focus();
  });
  applySearch();

  function setAllExpanded(expanded) {
    toggleButtons.forEach((button) => {
      setExpanded(button, expanded);
      if (searchExpansionSnapshot) {
        searchExpansionSnapshot.set(button.getAttribute("aria-controls"), expanded);
      }
    });
  }

  document.getElementById("expand-all").addEventListener("click", () => setAllExpanded(true));
  document.getElementById("collapse-all").addEventListener("click", () => setAllExpanded(false));

  function openAncestors(target) {
    const section = target.classList.contains("course-section")
      ? target
      : target.closest(".course-section");
    const unit = target.classList.contains("unit") ? target : target.closest(".unit");
    if (unit) setExpanded(unit.querySelector(":scope > .unit-header .unit-toggle"), true);
    if (section) setExpanded(section.querySelector(":scope > .section-header .section-toggle"), true);
  }

  function scrollToTarget(target) {
    window.requestAnimationFrame(() => {
      window.requestAnimationFrame(() => target.scrollIntoView({ behavior: "smooth", block: "start" }));
    });
  }

  document.querySelectorAll('.course-navigation a[href^="#"]').forEach((link) => {
    link.addEventListener("click", (event) => {
      const target = document.getElementById(link.getAttribute("href").slice(1));
      if (!target) return;
      event.preventDefault();
      if (searchInput.value) {
        searchInput.value = "";
        applySearch();
      }
      openAncestors(target);
      navigation.classList.remove("is-open");
      navToggle.setAttribute("aria-expanded", "false");
      window.history.replaceState(null, "", link.getAttribute("href"));
      scrollToTarget(target);
    });
  });

  navToggle.addEventListener("click", () => {
    const isOpen = !navigation.classList.contains("is-open");
    navigation.classList.toggle("is-open", isOpen);
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });

  function updateBackToTop() {
    backToTop.classList.toggle("is-visible", window.scrollY > 650);
  }
  window.addEventListener("scroll", updateBackToTop, { passive: true });
  updateBackToTop();

  backToTop.addEventListener("click", (event) => {
    event.preventDefault();
    window.history.replaceState(null, "", "#top");
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  if (window.location.hash) {
    const initialTarget = document.getElementById(window.location.hash.slice(1));
    if (initialTarget) {
      openAncestors(initialTarget);
      const restoreInitialAnchor = () => window.setTimeout(() => scrollToTarget(initialTarget), 0);
      window.addEventListener("load", restoreInitialAnchor, { once: true });
      if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
        window.MathJax.startup.promise.then(restoreInitialAnchor).catch(() => {});
      }
    }
  }

  window.ChecklistApp = Object.freeze({
    itemCount: checkboxes.length,
    updateProgress,
    applySearch
  });
})();
