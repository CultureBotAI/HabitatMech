/* Bind the shared content profile to HabitatMech's query-string browsers. */
function habitatContentFilters(onChange) {
  const profile = JSON.parse(document.getElementById('habitat-content-profile').textContent);
  const facets = window.MechContentFacets && window.MechContentFacets.create(profile);
  const controls = [...document.querySelectorAll('[data-content-filter]')];
  const states = {present: 'Recorded', missing: 'Not recorded', unassessed: 'Not assessed', inapplicable: 'Inapplicable'};
  const params = new URLSearchParams(location.search);
  document.getElementById('habitat-content-unavailable').hidden = Boolean(facets);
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
    control.disabled = !facets;
  }
  function selection() {
    return Object.fromEntries(controls.filter(c => c.value).map(c => [c.dataset.contentFilter, c.value]));
  }
  return {
    active: () => controls.some(c => c.value),
    reset: () => controls.forEach(c => { c.value = ''; }),
    available: Boolean(facets),
    rows(data, expected) {
      if (!Array.isArray(data) || data.length !== expected ||
          !data.every(row => Array.isArray(row) && typeof row[6] === 'string' &&
          row[6].length === profile.features.length && /^[+?/-]+$/.test(row[6]))) {
        throw new Error('Incompatible category index. Reload to retry.');
      }
      return data;
    },
    matches: () => facets ? facets.matching(selection()) : () => true,
    strip(vector) {
      if (facets) return facets.strip(vector);
      const text = document.createElement('small');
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
