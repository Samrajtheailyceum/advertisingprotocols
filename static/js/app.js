/* ============================================
   advertisingprotocols.com — Application JS
   ============================================ */

(function () {
    'use strict';

    // --- DOM References ---
    const searchForm = document.getElementById('search-form');
    const domainInput = document.getElementById('domain-input');
    const scanBtn = document.getElementById('scan-btn');
    const resultsSection = document.getElementById('results-section');
    const resultsError = document.getElementById('results-error');
    const resultsContent = document.getElementById('results-content');
    const errorTitle = document.getElementById('error-title');
    const errorMessage = document.getElementById('error-message');
    const errorRetry = document.getElementById('error-retry');

    // Results elements
    const resultsDomain = document.getElementById('results-domain');
    const resultsReachable = document.getElementById('results-reachable');
    const resultsEntity = document.getElementById('results-entity');
    const statProtocols = document.getElementById('stat-protocols');
    const statEntityType = document.getElementById('stat-entity-type');
    const statSellerId = document.getElementById('stat-seller-id');
    const statScanTime = document.getElementById('stat-scan-time');
    const checksGrid = document.getElementById('checks-grid');
    const protocolGrid = document.getElementById('protocol-grid');
    const noProtocols = document.getElementById('no-protocols');
    const rawFileSection = document.getElementById('raw-file-section');
    const rawFileContent = document.getElementById('raw-file-content');

    // Builder elements
    const builderEntity = document.getElementById('builder-entity');
    const builderType = document.getElementById('builder-type');
    const builderContact = document.getElementById('builder-contact');
    const builderProtocols = document.getElementById('builder-protocols');
    const builderAddBtn = document.getElementById('builder-add-btn');
    const builderCopyBtn = document.getElementById('builder-copy-btn');
    const builderOutputCode = document.getElementById('builder-output-code');

    // --- State ---
    let currentDomain = '';
    let isScanning = false;
    let debounceTimer = null;

    // --- Utility Functions ---

    /**
     * Normalize a domain string: trim, lowercase, strip protocol/paths.
     */
    function normalizeDomain(input) {
        let d = input.trim().toLowerCase();
        // Remove protocol
        d = d.replace(/^https?:\/\//, '');
        // Remove paths, query params, hash
        d = d.replace(/[\/\?#].*$/, '');
        // Remove trailing dots
        d = d.replace(/\.+$/, '');
        return d;
    }

    /**
     * Basic domain validation.
     */
    function isValidDomain(domain) {
        if (!domain || domain.length < 3) return false;
        // Must have at least one dot, only valid chars
        return /^[a-z0-9]([a-z0-9\-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9\-]*[a-z0-9])?)+$/.test(domain);
    }

    /**
     * Escape HTML to prevent XSS.
     */
    function escapeHtml(str) {
        const div = document.createElement('div');
        div.appendChild(document.createTextNode(str));
        return div.innerHTML;
    }

    /**
     * Copy text to clipboard.
     */
    function copyToClipboard(text, button) {
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(function () {
                showCopied(button);
            }).catch(function () {
                fallbackCopy(text, button);
            });
        } else {
            fallbackCopy(text, button);
        }
    }

    function fallbackCopy(text, button) {
        var textarea = document.createElement('textarea');
        textarea.value = text;
        textarea.style.position = 'fixed';
        textarea.style.opacity = '0';
        document.body.appendChild(textarea);
        textarea.select();
        try {
            document.execCommand('copy');
            showCopied(button);
        } catch (e) {
            // silent fail
        }
        document.body.removeChild(textarea);
    }

    function showCopied(button) {
        if (!button) return;
        var original = button.textContent;
        button.textContent = 'Copied!';
        button.classList.add('copied');
        setTimeout(function () {
            button.textContent = original;
            button.classList.remove('copied');
        }, 2000);
    }

    // --- Scanning ---

    /**
     * Main scan function: calls the API and renders results.
     */
    function scanDomain(domain) {
        domain = normalizeDomain(domain);

        if (!isValidDomain(domain)) {
            renderError('Invalid domain', 'Please enter a valid domain like "example.com". Do not include http:// or paths.');
            return;
        }

        if (isScanning) return;

        currentDomain = domain;
        isScanning = true;

        // Update UI state
        domainInput.value = domain;
        scanBtn.classList.add('loading');
        scanBtn.disabled = true;
        resultsSection.hidden = false;
        resultsError.hidden = true;
        resultsContent.hidden = true;

        // Update URL without reload
        var newUrl = window.location.pathname + '?domain=' + encodeURIComponent(domain);
        window.history.replaceState(null, '', newUrl);

        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });

        fetch('/api/scan?domain=' + encodeURIComponent(domain))
            .then(function (response) {
                if (!response.ok) {
                    return response.json().then(function (data) {
                        throw new Error(data.error || data.message || 'Scan failed (HTTP ' + response.status + ')');
                    }).catch(function (parseError) {
                        if (parseError.message && !parseError.message.includes('HTTP')) {
                            throw parseError;
                        }
                        throw new Error('Scan failed with status ' + response.status);
                    });
                }
                return response.json();
            })
            .then(function (data) {
                renderResults(data);
            })
            .catch(function (err) {
                renderError('Scan failed', err.message || 'Could not reach the server. Please try again.');
            })
            .finally(function () {
                isScanning = false;
                scanBtn.classList.remove('loading');
                scanBtn.disabled = false;
            });
    }

    /**
     * Render successful scan results.
     */
    function renderResults(data) {
        resultsError.hidden = true;
        resultsContent.hidden = false;

        // Domain and reachability
        resultsDomain.textContent = data.domain || currentDomain;

        if (data.reachable) {
            resultsReachable.textContent = 'Reachable';
            resultsReachable.className = 'results-reachable reachable';
        } else {
            resultsReachable.textContent = 'Unreachable';
            resultsReachable.className = 'results-reachable unreachable';
        }

        // Entity info
        var entityParts = [];
        if (data.entity_name) entityParts.push(escapeHtml(data.entity_name));
        if (data.entity_type) entityParts.push(escapeHtml(data.entity_type));
        if (data.source) entityParts.push('Source: ' + escapeHtml(data.source));
        resultsEntity.innerHTML = entityParts.join(' &middot; ');

        // Stats
        var protocolCount = (data.protocols && data.protocols.length) || 0;
        statProtocols.textContent = protocolCount;
        statEntityType.textContent = data.entity_type || '--';
        statSellerId.textContent = data.seller_id || '--';
        statScanTime.textContent = data.scan_time_ms ? data.scan_time_ms + 'ms' : '--';

        // File checks
        renderChecks(data.checks);

        // Protocols
        if (protocolCount > 0) {
            renderProtocols(data.protocols);
            protocolGrid.hidden = false;
            noProtocols.hidden = true;
        } else {
            protocolGrid.innerHTML = '';
            protocolGrid.hidden = true;
            noProtocols.hidden = false;
        }

        // Raw file
        if (data.checks && data.checks.adprotocols_txt && data.checks.adprotocols_txt.found && data.raw_content) {
            rawFileContent.textContent = data.raw_content;
            rawFileSection.hidden = false;
        } else if (protocolCount > 0) {
            rawFileContent.textContent = '# Raw content not available in API response';
            rawFileSection.hidden = false;
        } else {
            rawFileSection.hidden = true;
        }
    }

    /**
     * Render the file check cards.
     */
    function renderChecks(checks) {
        checksGrid.innerHTML = '';

        if (!checks) return;

        var checkOrder = [
            { key: 'adprotocols_txt', label: 'adprotocols.txt' },
            { key: 'ads_txt', label: 'ads.txt' },
            { key: 'sellers_json', label: 'sellers.json' },
            { key: 'app_ads_txt', label: 'app-ads.txt' },
            { key: 'adagents_json', label: 'adagents.json' }
        ];

        checkOrder.forEach(function (item) {
            var check = checks[item.key];
            if (!check) return;

            var card = document.createElement('div');
            card.className = 'check-card';

            var found = check.found;
            var iconClass = found ? 'found' : 'not-found';
            var iconChar = found ? '\u2713' : '\u2717';

            var nameHtml;
            if (found && check.url) {
                nameHtml = '<a href="' + escapeHtml(check.url) + '" target="_blank" rel="noopener">' + escapeHtml(item.label) + '</a>';
            } else {
                nameHtml = escapeHtml(item.label);
            }

            var metaHtml = '';
            if (found && check.lines) {
                metaHtml = '<div class="check-meta">' + check.lines + ' lines</div>';
            } else if (!found) {
                metaHtml = '<div class="check-meta">Not found</div>';
            }

            card.innerHTML =
                '<div class="check-icon ' + iconClass + '">' + iconChar + '</div>' +
                '<div>' +
                    '<div class="check-name">' + nameHtml + '</div>' +
                    metaHtml +
                '</div>';

            checksGrid.appendChild(card);
        });
    }

    /**
     * Render protocol cards.
     */
    function renderProtocols(protocols) {
        protocolGrid.innerHTML = '';

        if (!protocols || !protocols.length) return;

        protocols.forEach(function (p) {
            var card = document.createElement('div');
            card.className = 'protocol-card';

            var statusClass = 'status-' + (p.status || 'active');

            var endpointHtml = '';
            if (p.endpoint && p.endpoint !== '_' && p.endpoint !== '-') {
                endpointHtml =
                    '<div class="protocol-detail">' +
                        '<span class="protocol-detail-label">Endpoint</span>' +
                        '<span class="protocol-detail-value"><a href="' + escapeHtml(p.endpoint) + '" target="_blank" rel="noopener">' + truncateUrl(p.endpoint) + '</a></span>' +
                    '</div>';
            }

            card.innerHTML =
                '<div class="protocol-card-header">' +
                    '<span class="protocol-name">' + escapeHtml(p.protocol) + '</span>' +
                    '<span class="protocol-status ' + statusClass + '">' + escapeHtml(p.status || 'active') + '</span>' +
                '</div>' +
                '<div class="protocol-details">' +
                    '<div class="protocol-detail">' +
                        '<span class="protocol-detail-label">Version</span>' +
                        '<span class="protocol-detail-value">' + escapeHtml(p.version || '--') + '</span>' +
                    '</div>' +
                    '<div class="protocol-detail">' +
                        '<span class="protocol-detail-label">Role</span>' +
                        '<span class="protocol-detail-value">' + escapeHtml(p.role || '--') + '</span>' +
                    '</div>' +
                    endpointHtml +
                '</div>';

            protocolGrid.appendChild(card);
        });
    }

    /**
     * Truncate a long URL for display.
     */
    function truncateUrl(url) {
        if (!url) return '';
        if (url.length <= 48) return escapeHtml(url);
        return escapeHtml(url.substring(0, 45)) + '...';
    }

    /**
     * Render an error state.
     */
    function renderError(title, message) {
        resultsSection.hidden = false;
        resultsError.hidden = false;
        resultsContent.hidden = true;
        errorTitle.textContent = title || 'Error';
        errorMessage.textContent = message || 'Something went wrong. Please try again.';
    }


    // --- Interactive Builder ---

    var builderRowIndex = 1;

    /**
     * Initialize the builder: event listeners, generation.
     */
    function initBuilder() {
        // Add protocol row
        builderAddBtn.addEventListener('click', function () {
            addBuilderRow();
        });

        // Remove row delegation
        builderProtocols.addEventListener('click', function (e) {
            if (e.target.classList.contains('bp-remove')) {
                var row = e.target.closest('.builder-protocol-row');
                if (builderProtocols.children.length > 1) {
                    row.remove();
                }
                generateBuilderOutput();
            }
        });

        // Copy button
        builderCopyBtn.addEventListener('click', function () {
            var text = builderOutputCode.textContent;
            copyToClipboard(text, builderCopyBtn);
        });

        // Debounced generation on any input change
        var builderForm = document.querySelector('.builder-form');
        builderForm.addEventListener('input', function () {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(generateBuilderOutput, 300);
        });
        builderForm.addEventListener('change', function () {
            generateBuilderOutput();
        });
    }

    /**
     * Add a new protocol row to the builder.
     */
    function addBuilderRow() {
        var row = document.createElement('div');
        row.className = 'builder-protocol-row';
        row.setAttribute('data-index', builderRowIndex++);

        row.innerHTML =
            '<select class="bp-protocol">' +
                '<option value="">Select protocol...</option>' +
                '<option value="adcp">adcp</option>' +
                '<option value="ads_txt">ads_txt</option>' +
                '<option value="sellers_json">sellers_json</option>' +
                '<option value="app_ads_txt">app_ads_txt</option>' +
                '<option value="openrtb">openrtb</option>' +
                '<option value="prebid">prebid</option>' +
                '<option value="vast">vast</option>' +
                '<option value="vmap">vmap</option>' +
                '<option value="omsdk">omsdk</option>' +
                '<option value="uid2">uid2</option>' +
                '<option value="topics_api">topics_api</option>' +
                '<option value="attribution_reporting">attribution_reporting</option>' +
                '<option value="adagents">adagents</option>' +
                '<option value="schain">schain</option>' +
            '</select>' +
            '<input type="text" class="bp-version" placeholder="1.0">' +
            '<select class="bp-role">' +
                '<option value="publisher">publisher</option>' +
                '<option value="seller">seller</option>' +
                '<option value="buyer">buyer</option>' +
                '<option value="intermediary">intermediary</option>' +
                '<option value="vendor">vendor</option>' +
            '</select>' +
            '<input type="text" class="bp-endpoint" placeholder="https://... or _">' +
            '<select class="bp-status">' +
                '<option value="active">active</option>' +
                '<option value="testing">testing</option>' +
                '<option value="planned">planned</option>' +
                '<option value="deprecated">deprecated</option>' +
            '</select>' +
            '<button type="button" class="bp-remove" title="Remove">&times;</button>';

        builderProtocols.appendChild(row);
        generateBuilderOutput();
    }

    /**
     * Generate the adprotocols.txt output from builder inputs.
     */
    function generateBuilderOutput() {
        var entity = builderEntity.value.trim();
        var type = builderType.value;
        var contact = builderContact.value.trim();

        var lines = [];
        lines.push('# adprotocols.txt v1.0');

        if (entity) {
            lines.push('# Entity: ' + entity);
        }
        if (type) {
            lines.push('# Type: ' + type);
        }
        if (contact) {
            lines.push('# Contact: ' + contact);
        }

        lines.push('');

        var rows = builderProtocols.querySelectorAll('.builder-protocol-row');
        var hasProtocol = false;

        rows.forEach(function (row) {
            var protocol = row.querySelector('.bp-protocol').value;
            var version = row.querySelector('.bp-version').value.trim() || '1.0';
            var role = row.querySelector('.bp-role').value;
            var endpoint = row.querySelector('.bp-endpoint').value.trim() || '_';
            var status = row.querySelector('.bp-status').value;

            if (protocol) {
                lines.push(protocol + ' ' + version + ' ' + role + ' ' + endpoint + ' ' + status);
                hasProtocol = true;
            }
        });

        if (!hasProtocol) {
            builderOutputCode.textContent = '# Fill in the fields above to generate your file';
        } else {
            builderOutputCode.textContent = lines.join('\n');
        }
    }


    // --- Event Handlers ---

    // Form submit
    searchForm.addEventListener('submit', function (e) {
        e.preventDefault();
        var domain = domainInput.value;
        if (domain) {
            scanDomain(domain);
        }
    });

    // Error retry
    errorRetry.addEventListener('click', function () {
        if (currentDomain) {
            scanDomain(currentDomain);
        }
    });

    // URL parameter: auto-scan on load
    function checkUrlParams() {
        var params = new URLSearchParams(window.location.search);
        var domain = params.get('domain');
        if (domain) {
            domainInput.value = domain;
            scanDomain(domain);
        }
    }

    // --- Initialize ---
    initBuilder();
    checkUrlParams();

    // Focus the input on load (only if not auto-scanning)
    if (!new URLSearchParams(window.location.search).get('domain')) {
        domainInput.focus();
    }

})();
