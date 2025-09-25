// Employee Data Management
let employees = [
    {
        id: '101',
        name: 'John Doe',
        department: 'IT',
        email: 'john@example.com',
        phone: '+1-234-567-8900',
        jobTitle: 'Senior Developer',
        designation: 'Team Lead',
        address: '123 Tech Street',
        gender: 'Male',
        emergencyContact: '+1-234-567-8901',
        employeeType: 'Full-Time',
        manager: 'Jane Smith',
        location: 'In-Office',
        password: '********',
        shift: 'GENERAL',
        signature: 'John Doe',
        languages: 'English, Spanish',
        joiningDate: '2025-01-09',
        terminationDate: '',
        dob: '1990-05-15',
        basic: 18000,
        hra: 2500,
        conveyance: 1400,
        medical: 1500,
        other: 500,
        bonus: 250,
        bankName: 'Canara Bank',
        accountNumber: '121515***',
        uanNumber: '****************',
        esiNumber: '****************',
        sickLeave: 10,
        casualLeave: 10,
        earnedLeave: 8
    }
];

// DOM Elements
const employeeTableBody = document.getElementById('employeeTableBody');
const employeeModal = document.getElementById('employeeModal');
const deleteModal = document.getElementById('deleteModal');
const closeBtn = document.querySelector('.close');
let currentEmployee = null;

// Initialize Application
document.addEventListener('DOMContentLoaded', initializeApp);

function initializeApp() {
    renderEmployeeTable();
    setupEventListeners();
}

// Event Listeners Setup
function setupEventListeners() {
    // Modal Close Button
    closeBtn.addEventListener('click', () => closeModal(employeeModal));
    
    // Window Click for Modal Close
    window.addEventListener('click', (e) => {
        if (e.target === employeeModal) closeModal(employeeModal);
        if (e.target === deleteModal) closeModal(deleteModal);
    });
    
    // Delete Modal Buttons
    document.getElementById('cancelDelete').addEventListener('click', () => closeModal(deleteModal));
    document.getElementById('confirmDelete').addEventListener('click', handleDeleteConfirmation);
    
    // Edit Icons
    document.querySelectorAll('.edit-icon').forEach(icon => {
        icon.addEventListener('click', handleSectionEdit);
    });
    
    // Profile Picture Change
    document.querySelector('.change-pic-btn').addEventListener('click', handleProfilePictureChange);
}

// Table Rendering
function renderEmployeeTable() {
    employeeTableBody.innerHTML = employees.map(emp => `
        <tr>
            <td>${emp.id}</td>
            <td>${emp.name}</td>
            <td>${emp.department}</td>
            <td>${emp.email}</td>
            <td>${emp.jobTitle}</td>
            <td>${emp.designation}</td>
            <td>${emp.phone}</td>
            <td>
                <div class="action-buttons">
                    <button class="btn btn-view" onclick="viewEmployee('${emp.id}')">View</button>
                    <button class="btn btn-delete" onclick="showDeleteModal('${emp.id}')">Delete</button>
                </div>
            </td>
        </tr>
    `).join('');
}

// Modal Management
function viewEmployee(empId) {
    currentEmployee = employees.find(emp => emp.id === empId);
    if (currentEmployee) {
        populateModalData(currentEmployee);
        employeeModal.style.display = 'block';
    }
}

function populateModalData(employee) {
    // Personal Information
    document.getElementById('personalInfo').innerHTML = generatePersonalInfoHTML(employee);
    
    // Official Information
    document.getElementById('officialInfo').innerHTML = generateOfficialInfoHTML(employee);
    
    // Dates Information
    document.getElementById('datesInfo').innerHTML = generateDatesInfoHTML(employee);
    
    // Earnings Information
    document.getElementById('earningsInfo').innerHTML = generateEarningsInfoHTML(employee);
    
    // Account Information
    
    // Account Information
document.getElementById('accountInfo').innerHTML = generateAccountInfoHTML(employee);

// Leaves Information
document.getElementById('leavesInfo').innerHTML = generateLeavesInfoHTML(employee);

// Profile Information
document.querySelector('.profile-image').src = `/api/placeholder/120/120`;
document.getElementById('empSignature').textContent = employee.signature;
document.getElementById('empLanguages').textContent = employee.languages;
}

// Generate HTML for Personal Info
function generatePersonalInfoHTML(employee) {
    return `
        <div><span class="info-label">Address:</span> <span>${employee.address}</span></div>
        <div><span class="info-label">Gender:</span> <span>${employee.gender}</span></div>
        <div><span class="info-label">Emergency Contact:</span> <span>${employee.emergencyContact}</span></div>
        <div><span class="info-label">Employee Type:</span> <span>${employee.employeeType}</span></div>
    `;
}

// Generate HTML for Official Info
function generateOfficialInfoHTML(employee) {
    return `
        <div><span class="info-label">Manager:</span> <span>${employee.manager}</span></div>
        <div><span class="info-label">Location:</span> <span>${employee.location}</span></div>
        <div><span class="info-label">Shift:</span> <span>${employee.shift}</span></div>
        <div><span class="info-label">Password:</span> <span>${employee.password}</span></div>
    `;
}

// Generate HTML for Dates Info
function generateDatesInfoHTML(employee) {
    return `
        <div><span class="info-label">Joining Date:</span> <span>${employee.joiningDate}</span></div>
        <div><span class="info-label">Termination Date:</span> <span>${employee.terminationDate || 'N/A'}</span></div>
        <div><span class="info-label">Date of Birth:</span> <span>${employee.dob}</span></div>
    `;
}

// Generate HTML for Earnings Info
function generateEarningsInfoHTML(employee) {
    return `
        <div><span class="info-label">Basic:</span> <span>${employee.basic}</span></div>
        <div><span class="info-label">HRA:</span> <span>${employee.hra}</span></div>
        <div><span class="info-label">Conveyance:</span> <span>${employee.conveyance}</span></div>
        <div><span class="info-label">Medical:</span> <span>${employee.medical}</span></div>
        <div><span class="info-label">Other:</span> <span>${employee.other}</span></div>
        <div><span class="info-label">Bonus:</span> <span>${employee.bonus}</span></div>
    `;
}

// Generate HTML for Account Info
function generateAccountInfoHTML(employee) {
    return `
        <div><span class="info-label">Bank Name:</span> <span>${employee.bankName}</span></div>
        <div><span class="info-label">Account Number:</span> <span>${employee.accountNumber}</span></div>
        <div><span class="info-label">UAN Number:</span> <span>${employee.uanNumber}</span></div>
        <div><span class="info-label">ESI Number:</span> <span>${employee.esiNumber}</span></div>
    `;
}

// Generate HTML for Leaves Info
function generateLeavesInfoHTML(employee) {
    return `
        <div><span class="info-label">Sick Leave:</span> <span>${employee.sickLeave}</span></div>
        <div><span class="info-label">Casual Leave:</span> <span>${employee.casualLeave}</span></div>
        <div><span class="info-label">Earned Leave:</span> <span>${employee.earnedLeave}</span></div>
    `;
}

// Delete Modal Management
function showDeleteModal(empId) {
    currentEmployee = employees.find(emp => emp.id === empId);
    if (currentEmployee) {
        deleteModal.style.display = 'block';
    }
}

function handleDeleteConfirmation() {
    if (currentEmployee) {
        employees = employees.filter(emp => emp.id !== currentEmployee.id);
        renderEmployeeTable();
        closeModal(deleteModal);
    }
}

// Close Modal Function
function closeModal(modal) {
    modal.style.display = 'none';
}

// Handle Section Edit
function handleSectionEdit(e) {
    const section = e.target.getAttribute('data-section');
    alert(`Editing ${section} section`);
}

// Handle Profile Picture Change
function handleProfilePictureChange() {
    alert('Feature to change profile picture is not implemented yet.');
}
