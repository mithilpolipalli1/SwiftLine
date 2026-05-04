const API = 'http://localhost:8000/api';

function getToken() { return localStorage.getItem('cp_token'); }
function setToken(t) { localStorage.setItem('cp_token', t); }
function clearToken() { localStorage.removeItem('cp_token'); }
function redirectTo(path) { window.location.href = path; }

async function apiGet(endpoint) {
  const res = await fetch(API + endpoint, {
    headers: { 'Authorization': 'Bearer ' + getToken() }
  });
  if (res.status === 401) { clearToken(); redirectTo('/'); return null; }
  return res.json();
}

async function apiPost(endpoint, body) {
  const headers = { 'Content-Type': 'application/json' };
  if (getToken()) headers['Authorization'] = 'Bearer ' + getToken();
  const res = await fetch(API + endpoint, {
    method: 'POST', headers, body: JSON.stringify(body)
  });
  if (res.status === 401) { clearToken(); redirectTo('/'); return null; }
  return { ok: res.ok, status: res.status, data: await res.json() };
}

function showToast(message, type = 'success') {
  const toast = document.createElement('div');
  toast.className = `alert alert-${type === 'success' ? 'success' : 'error'}`;
  toast.style.cssText = 'position:fixed;top:16px;left:50%;transform:translateX(-50%);z-index:999;width:90%;max-width:400px;';
  toast.textContent = message;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

function generateAddress(phone) {
    const flatOptions = [101,202,303,404,505,606,707,808,909,1001];
    const buildings = ["Sai Residency","Green Valley Apartments","Royal Enclave",
        "Magnolia Classic","Sri Sai Towers","Lakshmi Nilayam","Paradise Residency",
        "Sunshine Apartments","Sri Venkata Towers","Golden Heights"];
    const areas = ["Madhapur","Gachibowli","Kukatpally","Miyapur","Kondapur",
        "Hitech City","Begumpet","Ameerpet","SR Nagar","Dilsukhnagar"];
    const cities = ["Hyderabad,Telangana,500081","Hyderabad,Telangana,500049",
        "Hyderabad,Telangana,500072","Hyderabad,Telangana,500018"];
    const seed = phone.split('').reduce((a, d) => a + parseInt(d || 0), 0);
    const flat = flatOptions[seed % flatOptions.length];
    const building = buildings[seed % buildings.length];
    const area = areas[(seed * 3) % areas.length];
    const city = cities[(seed * 7) % cities.length];
    return `Flat No ${flat}, ${building}, ${area}, ${city}`;
}

async function apiPut(endpoint, body) {
  const headers = { 'Content-Type': 'application/json' };
  if (getToken()) headers['Authorization'] = 'Bearer ' + getToken();
  const res = await fetch(API + endpoint, {
    method: 'PUT', headers, body: JSON.stringify(body)
  });
  if (res.status === 401) { clearToken(); redirectTo('/'); return null; }
  return { ok: res.ok, status: res.status, data: await res.json() };
}
