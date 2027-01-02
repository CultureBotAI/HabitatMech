/* Bind the shared content profile to HabitatMech's query-string browsers. */
class HabitatIndexMismatch extends Error {}

function showIndexFailure(status, error, message, retry) {
  const mismatch = error instanceof HabitatIndexMismatch;
  status.textContent = mismatch ? 'The page and category index are from different releases. ' : message;
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = mismatch ? 'Reload page' : 'Retry';
  button.addEventListener('click', mismatch ? () => location.reload() : retry);
  status.appendChild(button);
}

function habitatContentFilters(onChange) {
  const controls = [...document.querySelectorAll('[data-content-filter]')];
  const warning = document.getElementById('habitat-content-unavailable');
  const staticNotice = document.getElementById('habitat-content-static');
  if (staticNotice) staticNotice.hidden = true;
  let profile, facets, complete = true;
  try {
    const candidate = JSON.parse(document.getElementById('habitat-content-profile')?.textContent || 'null');
    if (candidate?.version === 1 && Array.isArray(candidate.features) &&
        candidate.features.length === controls.length && candidate.features.every((f, i) =>
          f?.key === controls[i].dataset.contentFilter && typeof f.short === 'string')) {
      profile = candidate;
      facets = window.MechContentFacets?.create(profile);
    }
  } catch {
    // A stale optional profile or library must leave the native catalogue usable.
  }
  function showAvailability() {
    if (warning) warning.hidden = Boolean(facets && complete);
    controls.forEach(control => { control.disabled = !(facets && complete); });
  }
  function validVector(vector) {
    return Boolean(profile && typeof vector === 'string' && vector.length === profile.features.length &&
      /^[+?/-]+$/.test(vector));
  }
  const states = {present: 'Recorded', missing: 'Not recorded', unassessed: 'Not assessed', inapplicable: 'Inapplicable'};
  const params = new URLSearchParams(location.search);
  showAvailability();
  for (const control of controls) {
    const value = params.get('content-' + control.dataset.contentFilter);
    if (Object.hasOwn(states, value)) {
      if (![...control.options].some(option => option.value === value)) {
        const option = new Option(states[value] + ' (0)', value);
        option.disabled = true;
        control.add(option);
      }
      control.value = value;
    }
    control.addEventListener('change', onChange);
  }
  function selection() {
    return Object.fromEntries(controls.filter(c => c.value).map(c => [c.dataset.contentFilter, c.value]));
  }
  return {
    active: () => controls.some(c => c.value),
    reset: () => controls.forEach(c => { c.value = ''; }),
    get available() { return Boolean(facets && complete); },
    rows(data, expected) {
      if (!Array.isArray(data) || data.length !== expected ||
          !data.every(row => Array.isArray(row) && row.length >= 8 &&
          [0, 1, 2, 3, 4, 5].every(i => typeof row[i] === 'string') && Number.isInteger(row[7]) && row[7] >= 0)) {
        throw new HabitatIndexMismatch('Incompatible category index.');
      }
      return data;
    },
    assessVectors(data) {
      if (complete && !data.every(row => validVector(row[6]))) {
        complete = false;
        showAvailability();
      }
    },
    matches: () => facets && complete ? facets.matching(selection()) : () => true,
    strip(vector) {
      if (!validVector(vector)) return '<small>Content details unavailable</small>';
      if (facets) return facets.strip(vector);
      const text = document.createElement('small');
      text.className = 'vector-text';
      text.textContent = profile.features.map((f, i) => (vector[i] === '-' ? '−' : vector[i]) + f.short).join(' ');
      return text.outerHTML;
    },
    sync(url) {
      for (const control of controls) {
        const key = 'content-' + control.dataset.contentFilter;
        if (control.value) url.searchParams.set(key, control.value);
        else url.searchParams.delete(key);
      }
    }
  };
}
