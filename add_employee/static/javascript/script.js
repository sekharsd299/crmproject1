document.getElementById('generatePassword').addEventListener('click', function () {
    const passwordField = document.getElementById('password');
    const generatedPassword = Math.random().toString(36).slice(-8); // Generate random 8-character password
    passwordField.value = generatedPassword;
    alert('Generated Password: ' + generatedPassword);
  });
  
// JavaScript for handling the "Save" button and file upload
document.getElementById('saveButton').addEventListener('click', function () {
  const joinDate = document.getElementById('joinDate').value;
  const terminationDate = document.getElementById('terminationDate').value;
  const dob = document.getElementById('dob').value;
  const language = document.getElementById('language').value;

  if (!joinDate || !dob) {
    alert('Please fill in all required fields.');
    return;
  }

  alert('Employee details saved successfully!');
});

// Handle file upload
const fileInput = document.getElementById('signature');
const uploadButton = document.querySelector('.upload-btn');

uploadButton.addEventListener('click', function () {
  fileInput.click();
});

fileInput.addEventListener('change', function () {
  if (fileInput.files.length > 0) {
    alert('Signature uploaded successfully!');
  }
});


// function nextStep(tabId) {
//   event.preventDefault();  // Prevent form submission or reload on "Save & Next"
//   const currentTab = document.querySelector('.nav-link.active');

//   // Existing logic for hiding success tab or switching to next
//   if (currentTab && currentTab.id === 'success-tab') {
//       document.getElementById("tabsWrapper").classList.add("d-none");
//   }

//   const nextTabButton = document.getElementById(tabId);
//   if (!nextTabButton) {
//       console.error('Next tab button not found for ID:', tabId);
//       return; // Exit if the next tab button doesn't exist
//   }

//   const nextTab = new bootstrap.Tab(nextTabButton);
//   nextTab.show();
// }

    // function nextStep(nextTabId) {
      // Find the current active tab and deactivate it
      // const activeTab = document.querySelector('.nav-link.active');
      // activeTab.classList.remove('active');
 
      // Find the current active tab content and deactivate it
      // const activeTabContent = document.querySelector('.tab-pane.show.active');
      // activeTabContent.classList.remove('show', 'active');
 
      // Activate the next tab
      // const nextTab = document.querySelector(`button[data-bs-target="#${nextTabId}"]`);
      // nextTab.classList.add('active');
 
      // Activate the corresponding tab content
    //   const nextTabContent = document.querySelector(`#${nextTabId}`);
    //   nextTabContent.classList.add('show', 'active');
    // }
    $(document).ready(function () {
      // Handle "Save and Next" button clicks
      $('.save-next').on('click', function () {
          // Get the next tab's ID from the data-next attribute
          var nextTabId = $(this).data('next');
          
          // Trigger click on the corresponding tab button
          $(nextTabId).trigger('click');
      });
  });



  document.getElementById('submitForm').addEventListener('click', function() {
    const employeeData = {
        firstName: document.getElementById('firstName').value,
        lastName: document.getElementById('lastName').value,
        email: document.getElementById('email').value,
        password: document.getElementById('password').value,
        role: document.getElementById('role').value,
        employeeCode: document.getElementById('employeeCode').value,
        jobTitle: document.getElementById('jobTitle').value,
        employeeType: document.getElementById('employeeType').value,
        department: document.getElementById('department').value,
        employeeManager: document.getElementById('employeeManager').value,
        location: document.getElementById('location').value,
        notificationOwn: document.getElementById('notificationOwn').checked,
        notificationManager: document.getElementById('notificationManager').checked,
        notificationAdmin: document.getElementById('notificationAdmin').checked,
        address1: document.getElementById('address1').value,
        address2: document.getElementById('address2').value,
        country: document.getElementById('country').value,
        state: document.getElementById('state').value,
        city: document.getElementById('city').value,
        zip: document.getElementById('zip').value,
        mobile: document.getElementById('mobile').value,
        emergencyContact: document.getElementById('emergencyContact').value,
        gender: document.getElementById('gender').value,
        joinDate: document.getElementById('joinDate').value,
        terminationDate: document.getElementById('terminationDate').value,
        dob: document.getElementById('dob').value,
        language: document.getElementById('language').value,
        basic: document.getElementById('basic').value,
        uanNumber: document.getElementById('uanNumber').value,
        hra: document.getElementById('hra').value,
        bankName: document.getElementById('bankName').value,
        companyAllowance: document.getElementById('companyAllowance').value,
        accountNumber: document.getElementById('accountNumber').value,
        medicalAllowance: document.getElementById('medicalAllowance').value,
        esiNumber: document.getElementById('esiNumber').value,
        otherAllowance: document.getElementById('otherAllowance').value,
        bonus: document.getElementById('bonus').value,
        leaves: [] // Leave data can be collected in an array for easy manipulation
    };

    // Collect leave data dynamically (this assumes that the leave table rows are added dynamically)
    const leaveRows = document.querySelectorAll('#leaveTable tr');
    leaveRows.forEach(function(row) {
        const leaveName = row.querySelector('.leaveName').textContent;
        const shortCode = row.querySelector('.shortCode').textContent;
        const numLeaves = row.querySelector('.numLeaves').textContent;

        employeeData.leaves.push({ leaveName, shortCode, numLeaves });
    });

    // Send the collected data to the backend
    fetch('/api/add_employee/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(employeeData),
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('Employee added successfully!');
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Something went wrong!');
    });
});


  