// Fills the District dropdown from the chosen State, and reloads the page when something changes.
document.querySelectorAll('.place-picker').forEach(function (box) {
  var st = box.querySelector('.sel-state');
  var di = box.querySelector('.sel-district');
  var form = box.closest('form');
  var places = window.PLACES || {};

  function option(value, text) {
    var o = document.createElement('option');
    o.value = value; o.textContent = text; return o;
  }
  function fill(selected) {
    di.innerHTML = '';
    var list = st.value === 'All' ? [] : (places[st.value] || []);
    di.appendChild(option('All', st.value === 'All' ? '-' : 'All districts'));
    list.forEach(function (d) { di.appendChild(option(d, d)); });
    di.value = (selected === 'All' || list.indexOf(selected) >= 0) ? selected : 'All';
    di.disabled = st.value === 'All';
  }
  function send() {
    try { sessionStorage.setItem('scrollY', String(window.scrollY)); } catch (e) {}
    form.submit();
  }
  fill(di.dataset.selected);
  // 1) pick a State -> its districts appear in the District list and the page shows that state's values
  st.addEventListener('change', function () { fill('All'); send(); });
  // 2) pick a District -> the page shows that district's values
  di.addEventListener('change', send);
});

// keep the same scroll position after a dropdown reload
try {
  var y = sessionStorage.getItem('scrollY');
  if (y !== null) { window.scrollTo(0, parseInt(y, 10)); sessionStorage.removeItem('scrollY'); }
} catch (e) {}
