(function () {
    function unique(values) {
        return Array.from(new Set(values));
    }

    function collectInlineKeys() {
        var keyInputs = document.querySelectorAll('input[id$="-key"]');
        var keys = [];
        keyInputs.forEach(function (input) {
            var value = (input.value || '').trim();
            if (value) {
                keys.push(value);
            }
        });
        return unique(keys).sort();
    }

    function insertAtCursor(textarea, token) {
        var start = textarea.selectionStart || 0;
        var end = textarea.selectionEnd || 0;
        var current = textarea.value || '';
        textarea.value = current.slice(0, start) + token + current.slice(end);
        textarea.focus();
        var pos = start + token.length;
        textarea.setSelectionRange(pos, pos);
        textarea.dispatchEvent(new Event('input', { bubbles: true }));
    }

    function insertToken(token) {
        if (window.CKEDITOR && CKEDITOR.instances && CKEDITOR.instances.id_content) {
            CKEDITOR.instances.id_content.insertText(token);
            return;
        }

        var textarea = document.getElementById('id_content');
        if (textarea) {
            insertAtCursor(textarea, token);
        }
    }

    function buildHelperUi() {
        var contentField = document.getElementById('id_content');
        if (!contentField) {
            return;
        }

        if (document.getElementById('inline-token-toolbar')) {
            return;
        }

        var toolbar = document.createElement('div');
        toolbar.id = 'inline-token-toolbar';
        toolbar.style.margin = '12px 0';
        toolbar.style.padding = '10px';
        toolbar.style.border = '1px solid #d0d7de';
        toolbar.style.borderRadius = '6px';
        toolbar.style.background = '#f8fafc';

        var label = document.createElement('strong');
        label.textContent = 'Inline Image Token Helper';
        label.style.display = 'block';
        label.style.marginBottom = '8px';

        var row = document.createElement('div');
        row.style.display = 'flex';
        row.style.flexWrap = 'wrap';
        row.style.gap = '8px';
        row.style.alignItems = 'center';

        var select = document.createElement('select');
        select.id = 'inline-image-key-select';
        select.style.minWidth = '220px';

        var customInput = document.createElement('input');
        customInput.type = 'text';
        customInput.placeholder = 'or type key (example: intro)';
        customInput.style.minWidth = '220px';

        var insertButton = document.createElement('button');
        insertButton.type = 'button';
        insertButton.className = 'button';
        insertButton.textContent = 'Insert Token';

        var hint = document.createElement('div');
        hint.style.marginTop = '8px';
        hint.style.color = '#475569';
        hint.style.fontSize = '12px';
        hint.textContent = 'Inserts [[img:key]] at the current cursor position in editor.';

        function refreshSelect() {
            var keys = collectInlineKeys();
            select.innerHTML = '';

            var defaultOption = document.createElement('option');
            defaultOption.value = '';
            defaultOption.textContent = keys.length ? 'Select existing key' : 'No inline keys yet';
            select.appendChild(defaultOption);

            keys.forEach(function (key) {
                var option = document.createElement('option');
                option.value = key;
                option.textContent = key;
                select.appendChild(option);
            });
        }

        insertButton.addEventListener('click', function () {
            var chosen = (customInput.value || '').trim() || (select.value || '').trim();
            if (!chosen) {
                return;
            }
            insertToken('[[img:' + chosen + ']]');
        });

        document.addEventListener('input', function (event) {
            if (event.target && event.target.id && event.target.id.endsWith('-key')) {
                refreshSelect();
            }
        });

        // Refresh keys when admin inline rows are added/removed.
        document.addEventListener('click', function (event) {
            var target = event.target;
            if (!target) {
                return;
            }

            var isInlineAction =
                target.closest('.add-row') ||
                target.classList.contains('inline-deletelink') ||
                target.closest('.inline-deletelink');

            if (isInlineAction) {
                window.setTimeout(refreshSelect, 0);
            }
        });

        // Django admin emits this event for newly added inline forms.
        document.addEventListener('formset:added', function () {
            refreshSelect();
        });

        row.appendChild(select);
        row.appendChild(customInput);
        row.appendChild(insertButton);
        toolbar.appendChild(label);
        toolbar.appendChild(row);
        toolbar.appendChild(hint);

        var fieldBox = contentField.closest('.form-row, .field-content') || contentField.parentElement;
        if (fieldBox && fieldBox.parentNode) {
            fieldBox.parentNode.insertBefore(toolbar, fieldBox.nextSibling);
        } else {
            contentField.parentNode.appendChild(toolbar);
        }

        refreshSelect();
    }

    document.addEventListener('DOMContentLoaded', buildHelperUi);
})();
