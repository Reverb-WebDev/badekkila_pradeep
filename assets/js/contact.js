const contactForm = document.querySelector('.contact-form');

contactForm.addEventListener('submit', event => {
  event.preventDefault();
  const fields = new FormData(contactForm);
  const body = [
    `Name: ${fields.get('Name')}`,
    `Email: ${fields.get('Email')}`,
    `Project: ${fields.get('Project')}`,
    '',
    fields.get('Details'),
  ].join('\r\n');
  const subject = encodeURIComponent('Portfolio booking enquiry');
  window.location.href = `${contactForm.action}?subject=${subject}&body=${encodeURIComponent(body)}`;
});

contactForm.hidden = false;
