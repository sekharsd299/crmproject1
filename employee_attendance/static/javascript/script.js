// static/js/attendance.js
let currentView = 'present';

const headers = {
    present: ['EMP ID', 'EMP NAME', 'DEPARTMENT', 'IN-TIME', 'OUT-TIME', 'WORK IN HOURS', 'REMARKS'],
    late: ['EMP ID', 'EMP NAME', 'DEPARTMENT', 'DATE', 'IN-TIME', 'OUT-TIME', 'EXPECTED TIME', 'STATUS'],
    leaves: ['EMP ID', 'EMP NAME', 'DEPARTMENT', 'DESIGNATION', 'LEAVE TYPE', 'START DATE', 'END DATE', 'REASON', 'STATUS']
};

// Initialize the dashboard
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    loadData('present');
});

// Load statistics
async function loadStats() {
    try {
        const response = await fetch('/api/attendance-data/?type=stats');
        const data = await response.json();
        
        if (data.status === 'success') {
            document.getElementById('presentCount').textContent = data.data.total_present;
            document.getElementById('lateCount').textContent = data.data.total_late;
            document.getElementById('leavesCount').textContent = data.data.total_leaves;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Load data based on type
async function loadData(type) {
    currentView = type;
    showLoading(true);
    updateTableHeaders(type);
    updateActiveCard(type);

    try {
        const searchTerm = document.getElementById('searchInput').value;
        const url = `/api/attendance-data/?type=${type}${searchTerm ? `&search=${searchTerm}` : ''}`;
        const response = await fetch(url);
        const data = await response.json();
        
        if (data.status === 'success') {
            updateTable(data.data);
        }
    } catch (error) {
        console.error('Error loading data:', error);
        showNoData();
    } finally {
        showLoading(false);
    }
}

function updateTableHeaders(type) {
    const headerRow = document.createElement('tr');
    headers[type].forEach(header => {
        const th = document.createElement('th');
        th.textContent = header;
        headerRow.appendChild(th);
    });
    document.getElementById('tableHead').innerHTML = '';
    document.getElementById('tableHead').appendChild(headerRow);
}

function updateActiveCard(type) {
    document.querySelectorAll('.card').forEach(card => card.classList.remove('active'));
    document.getElementById(`${type}Card`).classList.add('active');
}

function updateTable(data) {
    const tableBody = document.getElementById('tableBody');
    tableBody.innerHTML = '';
    
    if (data.length === 0) {
        showNoData();
        return;
    }

    data.forEach(item => {
        const row = document.createElement('tr');
        headers[currentView].forEach(header => {
            const td = document.createElement('td');
            const key = header.toLowerCase().replace(/[\s-]+/g, '_');
            td.textContent = item[key] || '';
            row.appendChild(td);
        });
        tableBody.appendChild(row);
    });

    document.getElementById('noDataMessage').style.display = 'none';
}

function showLoading(show) {
    document.getElementById('loadingSpinner').style.display = show ? 'flex' : 'none';
    document.getElementById('dataTable').style.display = show ? 'none' : 'table';
}

function showNoData() {
    document.getElementById('dataTable').style.display = 'none';
    document.getElementById('noDataMessage').style.display = 'block';
}

function searchEmployees() {
    loadData(currentView);
}

function downloadData() {
    const searchTerm = document.getElementById('searchInput').value;
    const url = `/api/attendance-data/?type=${currentView}&download=true${searchTerm ? `&search=${searchTerm}` : ''}`;
    window.location.href = url;
}


// script.js
const tabBtns = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

tabBtns.forEach((btn, index) => {
  btn.addEventListener('click', () => {
    // Remove active class from all tabs
    tabBtns.forEach(b => b.classList.remove('active'));
    tabContents.forEach(c => c.style.display = 'none');

    // Add active class to clicked tab and show corresponding content
    btn.classList.add('active');
    tabContents[index].style.display = 'block';
  });
});

// Fetch and populate table data
fetch('/employee-leave-data')
  .then(response => response.json())
  .then(data => {
    const tableBody = document.querySelector('tbody');
    data.forEach(row => {
      const tr = document.createElement('tr');
      Object.values(row).forEach(value => {
        const td = document.createElement('td');
        td.textContent = value;
        tr.appendChild(td);
      });
      tableBody.appendChild(tr);
    });
  });