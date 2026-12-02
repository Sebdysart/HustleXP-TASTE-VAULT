from fixtures import FIX as BASE_FIX, D1, R1
FIX = dict(BASE_FIX)
ORG = 'film-biz-1'
WS = {'id': ORG, 'displayName': 'Redmond gutter business', 'providerEnabled': True, 'clientEnabled': False,
      'verificationStatus': 'VERIFIED', 'payoutStatus': 'ACTIVE', 'role': 'OWNER', 'memberCount': 1, 'locationCount': 1}
PROP = {'proposal_id': 'film-prop-1', 'task_draft_id': 'film-draft-1', 'status': 'PENDING', 'title': 'Clean the gutters on a 2-story home',
        'scope_summary': 'Clear about 140 feet of gutter on a 2-story home and haul the leaves away.', 'business_name': 'Redmond gutter business',
        'business_organization_id': ORG, 'expires_at': '2026-12-03T17:05:00.000Z', 'created_at': '2026-12-02T17:06:00.000Z', 'quote_id': None,
        'category': 'home_services', 'region': 'Redmond, WA', 'zip': '98052', 'raw_input': D1 + ' ' + R1,
        'requested_schedule_mode': 'DATED', 'requested_service_start_date': '2026-12-05', 'requested_service_end_date': '2026-12-05',
        'requested_time_preference': 'MORNING', 'preferred_arrival_window_start': None, 'preferred_arrival_window_end': None,
        'quoteCapabilities': None, 'assessmentRequestId': None, 'assessmentStatus': None, 'draft_status': 'OPEN', 'closure_reason': None,
        'rejection_reason': None}
FIX.update({
  'user.me': {'id': 'film-biz-user', 'name': None, 'email': 'owner@example.com', 'phone': None, 'defaultMode': 'worker', 'hasCompletedOnboarding': True, 'canAccessOps': False},
  'businessWorkspace.listMine': [WS],
  'marketplaceChat.listMine': {'items': [], 'nextCursor': None, 'unread': []},
  'businessPayment.getStatus': {'organizationId': ORG, 'environment': 'production', 'status': 'active', 'providerStatus': 'active', 'chargesEnabled': True, 'onboardingAction': 'none'},
  'businessProposal.list': [PROP],
  'businessProposal.get': PROP,
  'businessQuote.listForOrganization': {'items': [], 'nextCursor': None},
  'businessTask.listForOrganization': {'tasks': [], 'nextCursor': None},
  'businessWorkspace.getBusinessAddress': {'id': 'film-addr-1', 'exactAddress': 'Redmond, WA 98052', 'roughLocation': 'Redmond, WA',
      'postalCode': '98052', 'regionCode': 'WA', 'timezone': 'America/Los_Angeles'},
  'businessWorkspace.getCapabilities': {'organizationId': ORG, 'jurisdictionCode': None, 'businessVerification': 'VERIFIED', 'categories': [
      {'categoryCode': 'home_services', 'categoryLabel': 'Home services', 'selected': True, 'capabilities': [
        {'id': 'film-cap-1', 'code': 'gutter_cleaning', 'label': 'Gutter cleaning', 'category': 'home_services', 'categoryLabel': 'Home services',
         'selectedByBusiness': True, 'reviewStatus': 'APPROVED', 'runtimeEligibility': True, 'canApprove': False, 'approvedAt': '2026-11-20T00:00:00.000Z',
         'approvedBy': None, 'reasons': [], 'requirements': [], 'evaluatedAt': '2026-12-01T00:00:00.000Z'}]}]},
})
FIX.update({
  'providerAgreement.status': {'organization': {'id': ORG, 'legalName': 'Redmond gutter business', 'displayName': 'Redmond gutter business',
      'businessRegistrationUbi': None, 'providerEnabled': True, 'active': True},
    'requirement': {'required': False, 'met': True, 'version': None, 'satisfiedByAcceptanceId': None},
    'acceptances': [], 'actor': {'role': 'OWNER', 'canAccept': False}, 'acceptanceStatement': 'film'},
  'businessPayment.overview': {'environment': 'production', 'provider': 'tilled', 'merchant': {'status': 'active', 'processingReady': True,
      'onboardingStatus': 'active', 'lastRefreshedAt': None, 'updatedAt': '2026-12-01T00:00:00.000Z', 'needsSupport': False},
    'overview': None, 'disputes': {'supported': True}, 'settlement': {'supported': False}},
})
FIX.update({
  'serviceScope.providerOptions': {'policyVersion': 'film-1',
    'context': {'kind': 'PROPOSAL', 'organizationId': ORG, 'opportunityId': 'film-prop-1'},
    'quoteSubmission': {'available': True, 'reason': None, 'existingQuoteId': None},
    'options': [{'capabilityCode': 'gutter_cleaning', 'category': 'home_services', 'retired': False, 'variantRequired': True,
                 'variants': [{'key': 'two_story', 'description': 'Gutter cleaning, 2-story home', 'scopeConstraints': None, 'supported': True}]}],
    'customerSelections': [{'capabilityCode': 'gutter_cleaning', 'serviceVariant': 'two_story'}],
    'pricing': {'version': 'quote-pricing-requirement-v1', 'mode': 'COMBINED_TOTAL', 'reason': None,
                'lines': [{'lineKey': 'l1', 'capabilityCode': 'gutter_cleaning', 'serviceVariant': 'two_story',
                           'label': 'Gutter cleaning, 2-story home', 'taxTreatment': 'SERVICE', 'priceRequired': True}]}},
})
def _estimate(inp):
    cents = (inp or {}).get('providerQuoteCents')
    fee = round(cents * 0.075) if cents else None
    return {'status': 'COMPLETE_ESTIMATE', 'reason': None, 'quoteFeeModelVersion': 3, 'feePolicyId': 'film-fee', 'feeTiers': None, 'currency': 'usd',
            'providerQuoteCents': cents, 'commissionRateBps': 750, 'commissionCents': fee,
            'preTaxCustomerTotalCents': (cents + fee) if cents else None, 'salesTaxCents': None,
            'estimatedCustomerTotalCents': (cents + fee) if cents else None, 'estimatedProcessingFeeCents': None, 'estimatedProviderNetCents': None,
            'processingEstimateRateBps': 0, 'processingEstimateFixedCents': 0, 'processingEstimateComplete': False, 'processingEstimateBasis': None,
            'taxStatus': 'NON_TAXABLE', 'isEstimate': True, 'paymentAuthority': False, 'estimateModel': 'V6_MERCHANT_PROCESSING_REFERENCE_V1',
            'pricingSource': 'film', 'pricingConfigurationId': None, 'serviceEligibilityEvaluated': False, 'quotePaymentEconomicsVersion': None,
            'context': {'kind': 'PROPOSAL', 'organizationId': ORG, 'draftId': 'film-draft-1', 'quoteVersionId': None}}
FIX['businessQuoteEconomics.preview'] = _estimate
FIX['businessProposal.quote'] = {'quoteId': 'film-bq-1', 'quoteVersionId': 'film-bqv-1', 'quoteStatus': 'submitted'}
_sent = {'v': False}
def _quote(inp):
    _sent['v'] = True
    return {'quoteId': 'film-bq-1', 'quoteVersionId': 'film-bqv-1', 'quoteStatus': 'submitted'}
def _prop(inp):
    if not _sent['v']: return PROP
    p = dict(PROP); p.update({'status': 'QUOTED', 'quote_id': 'film-bq-1',
        'quoteCapabilities': {'canWithdrawQuote': True, 'canRequestWithdrawal': False, 'customerCheckoutOpen': False, 'paymentStatusLabel': 'Awaiting customer'}})
    return p
def _plist(inp): return [_prop(inp)]
def _bquotes(inp):
    if not _sent['v']: return {'items': [], 'nextCursor': None}
    return {'items': [{'quoteId': 'film-bq-1', 'quoteVersionId': 'film-bqv-1', 'acquisitionOrigin': 'direct_proposal', 'quoteStatus': 'submitted',
        'displayStatus': 'submitted', 'taskDraftId': 'film-draft-1', 'taskId': None, 'title': PROP['title'], 'category': 'home_services',
        'customerName': None, 'region': 'Redmond, WA', 'zip': '98052', 'customerTotalCents': 19350, 'payoutCents': 18000,
        'arrivalWindowStart': None, 'arrivalWindowEnd': None, 'expiresAt': '2026-12-03T17:05:00.000Z', 'createdAt': '2026-12-02T17:20:00.000Z',
        'updatedAt': '2026-12-02T17:20:00.000Z', 'claimLinkId': None, 'proposalId': 'film-prop-1'}], 'nextCursor': None}
FIX.update({'businessProposal.quote': _quote, 'businessProposal.get': _prop, 'businessProposal.list': _plist, 'businessQuote.listForOrganization': _bquotes})
