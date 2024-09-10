window.addEventListener("load", function() {
    console.log('Custom admin JS loaded');

    // Define the field order
    const fieldOrder = ['item', 'quantity', 'price'];

    document.addEventListener("keydown", function (event) {
        if (event.key === 'Enter') {
            event.preventDefault();
            console.log('Enter key pressed on input');

            // Get the currently focused element
            const currentElement = event.target;
            console.log('Currently focused element:', currentElement);

            // Check if the current element is part of a form
            const formElement = currentElement.closest('form');
            if (formElement) {
                console.log('Current element is part of a form');

                // Handle regular input fields
                if (currentElement.tagName === 'INPUT') {
                    const fieldName = currentElement.name;
                    const currentIndex = fieldOrder.indexOf(fieldName);

                    if (currentIndex !== -1) {
                        let nextFieldName;

                        // Move to the next field in the order
                        if (fieldName === 'quantity') {
                            nextFieldName = 'price';
                        } else if (fieldName === 'item') {
                            nextFieldName = 'quantity';
                        } else {
                            nextFieldName = fieldOrder[currentIndex + 1];
                        }

                        if (nextFieldName) {
                            const nextElement = Array.from(formElement.elements).find(el => el.name === nextFieldName);
                            if (nextElement) {
                                console.log(`Focusing on next field: ${nextFieldName}`);
                                nextElement.focus();
                            } else {
                                console.log('Next field element not found');
                            }
                        } else {
                            console.log('No next field in order');
                        }
                    } else {
                        console.log('Current field is not in fieldOrder');
                    }
                } else if ($(currentElement).hasClass('select2-search__field')) {
                    // Handle Select2 dropdowns
                    const select2Element = $(currentElement).closest('.select2-container').prev('select');
                    if (select2Element.length) {
                        const fieldName = select2Element.attr('name');
                        const currentIndex = fieldOrder.indexOf(fieldName);
                        const nextFieldName = fieldOrder[currentIndex + 1];
                        if (nextFieldName) {
                            const nextElement = Array.from(formElement.elements).find(el => el.name === nextFieldName);
                            if (nextElement) {
                                console.log(`Focusing on next field: ${nextFieldName}`);
                                nextElement.focus();
                            } else {
                                console.log('Next field element not found');
                            }
                        } else {
                            console.log('No next field in order');
                        }
                    } else {
                        console.log('Select2 element not found');
                    }
                }
            } else {
                // If current element is not part of a form
                if (currentElement.tagName === 'INPUT' && currentElement.type === 'number') {
                    if (currentElement.id.includes('quantity')) {
                        console.log('Current element id contains "quantity"');
                        // Focus the next number input with id containing "price"
                        const nextPriceInput = Array.from(document.querySelectorAll('input[type="number"]')).find(el => el.id.includes('price'));
                        if (nextPriceInput) {
                            console.log('Focusing on next number input with id containing "price"');
                            nextPriceInput.focus();
                        } else {
                            console.log('No next number input with id containing "price" found');
                        }
                    } else {
                        console.log('Current element id does not contain "quantity"');
                        // Move focus to the next number input with id containing 'quantity'
                        const nextQuantityInput = Array.from(document.querySelectorAll('input[type="number"]')).find(el => el.id.includes('quantity'));
                        if (nextQuantityInput) {
                            console.log('Focusing on next number input with id containing "quantity"');
                            nextQuantityInput.focus();
                        } else {
                            console.log('No next number input with id containing "quantity" found');
                        }
                    }
                } else {
                    console.log('Current element is not a number input');
                }
            }
        }
    });
});









// remove icons
document.addEventListener('DOMContentLoaded', function() {
    // Hide pencil (edit) icons
    document.querySelectorAll('.related-widget-wrapper-link').forEach(function(item) {
        item.style.display = 'none';
    });

    // Hide plus (+) icons
    document.querySelectorAll('.add-related').forEach(function(item) {
        item.style.display = 'none';
    });

    // Hide the 'x' (delete) icons
    document.querySelectorAll('.related-widget-wrapper .deletelink').forEach(function(item) {
        item.style.display = 'none';
    });
});


