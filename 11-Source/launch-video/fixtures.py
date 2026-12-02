import copy
EV = lambda q: [{'source': 'customer', 'quote': q}]
D1 = "Clean the gutters on my 2-story house. They're full of leaves."
R1 = 'Two stories, about 140 feet of gutter around the house.'

def work(full=False):
    return {'id': 'w1', 'parentId': None, 'action': 'clean', 'actionText': 'Clean', 'target': 'gutters', 'capabilityCode': 'gutter_cleaning',
            'evidence': EV('Clean the gutters'),
            'amount': ({'kind': 'measurement', 'value': 140, 'unit': 'ft', 'approximate': True, 'evidence': EV('about 140 feet of gutter'), 'measures': 'gutter length', 'display': 'About 140 ft of gutter'} if full else None),
            'location': {'value': '2-story house', 'evidence': EV('my 2-story house'), 'display': '2-story home'},
            'materialHandling': None, 'transport': None, 'materials': None, 'equipment': None,
            'conditions': [{'value': 'full of leaves', 'evidence': EV("They're full of leaves"), 'display': 'Full of leaves'}],
            'outcome': None, 'access': [], 'constraints': [], 'providerAssessment': [], 'supplies': [], 'context': [], 'title': 'Gutter cleaning'}

def candidate(full=False):
    return {'version': 1, 'title': 'Clean the gutters on a 2-story home', 'summary': 'Clear the gutters on a two-story house; they are full of leaves.',
            'workItems': [work(full)], 'exclusions': [], 'removedWork': [], 'unresolved': ([] if full else [{'workId': 'w1', 'need': 'gutter_length', 'note': 'How much gutter'}])}

def card(full):
    facts = [{'label': 'Home', 'value': '2 stories'}, {'label': 'Condition', 'value': 'Full of leaves'}]
    if full: facts.insert(1, {'label': 'Gutter length', 'value': 'About 140 ft'})
    return {'workId': 'w1', 'title': 'Gutter cleaning', 'facts': facts, 'materials': [], 'equipment': [], 'instructions': ['Haul the leaves away'] if full else [], 'assess': []}

def block(full):
    return {'version': 4, 'conversationId': 'film-conv-1', 'category': 'home_services', 'state': {'version': 4, 'film': 2 if full else 1},
            'classificationReceipt': 'film-receipt', 'status': 'ready' if full else 'asking',
            'assistant': {'message': ("Got it. Here’s your request." if full else 'How many stories is the house, and about how long are the gutters?'), 'questions': []},
            'candidate': candidate(full),
            'workSummary': {'title': 'Clean the gutters on a 2-story home', 'summary': 'Clear the gutters on a two-story house; they are full of leaves.',
                            'items': [{'workId': 'w1', 'text': 'Gutter cleaning', 'card': card(full)}], 'description': D1, 'excluded': [], 'shared': []},
            'decision': None, 'unresolved': None, 'holds': [],
            'next': 'operational_details' if full else 'conversation', 'budget': {'modelTurns': 2 if full else 1, 'maxModelTurns': 8},
            'activities': ({'selections': [{'capabilityCode': 'gutter_cleaning', 'serviceVariant': 'standard'}], 'unresolved': [], 'complete': True} if full else None)}

FIX = {
  'user.me': {'id': 'film-user', 'name': 'Riley', 'email': 'riley@example.com', 'phone': None, 'defaultMode': 'poster', 'hasCompletedOnboarding': True, 'canAccessOps': False},
  'webPostTask.intakeProtection': {'required': False},
  'webPostTask.classifyIntake': {'category': 'home_services', 'classificationReceipt': 'film-receipt', 'conversation': block(False)},
  'webPostTask.consolidateIntake': {'conversation': block(True), 'replayed': False},
}

NOW = '2026-12-02T17:20:00.000Z'
DRAFT = {'id': 'film-draft-1', 'title': 'Clean the gutters on a 2-story home', 'state': 'OPEN', 'category': 'home_services', 'created_at': '2026-12-02T17:05:00.000Z',
         'scope_summary': 'Clear all 140 ft of gutter and haul the leaves away', 'request_scope_summary': 'Gutter cleaning · 2-story home · about 140 ft',
         'raw_input': D1, 'viewer_role': 'poster', 'requested_schedule_mode': 'flexible', 'requested_service_start_date': '2026-12-05',
         'requested_service_end_date': '2026-12-05', 'requested_time_preference': 'MORNING', 'can_delete': False, 'customer_finalization': None}
LIFE = {'state': 'quote_submitted', 'selected': False, 'acceptedAt': None, 'checkoutExpiresAt': None, 'paymentConfirmed': False, 'taskId': None,
        'capabilities': {'canConfirmReadyQuote': False, 'canAcceptQuote': True, 'canStartCheckout': False, 'canResumeCheckout': False,
                         'canCancelAcceptedQuote': False, 'canRequestBusinessWithdrawal': False, 'paymentReconciliationRequired': False, 'canOpsReconcile': False,
                         'canOpsCancelIntent': False, 'canOpsReleaseSelection': False, 'canOpsRetryFinalization': False, 'canOpsResolveCompensation': False}}
QUOTE = {'quoteId': 'film-quote-1', 'quoteVersionId': 'film-qv-1', 'status': 'submitted', 'businessOrganizationId': 'film-org-1',
         'businessAlias': 'Redmond gutter business', 'businessVerified': True, 'averageRating': None, 'reviewCount': 0,
         'customerDescription': 'Clear all 140 ft of gutter and haul the leaves away', 'totalCents': 19350, 'providerQuoteCents': 18000,
         'customerFeeCents': 1350, 'customerTotalCents': 19350, 'feeModelVersion': 2, 'grossCustomerTotalCents': 19350,
         'arrivalWindowStart': '2026-12-05T16:00:00.000Z', 'arrivalWindowEnd': '2026-12-05T19:00:00.000Z', 'scheduleResponse': 'CUSTOMER_WINDOW',
         'proposedTimePreference': 'MORNING', 'expiresAt': '2026-12-04T17:00:00.000Z', 'createdAt': '2026-12-02T17:18:00.000Z', 'paymentLifecycle': LIFE, 'sameVisit': False}
FIX.update({
  'task.listDraftsByPoster': {'drafts': [DRAFT], 'nextCursor': None},
  'task.listByPoster': {'tasks': [], 'nextCursor': None},
  'task.getDraftById': DRAFT,
  'quoteDecision.listForDraft': [QUOTE],
  'notification.list': [],
  'marketplaceChat.listMine': None,
})
FIX.update({
  'businessAssessment.listForPosterDraft': [],
  'serviceSplit.getForDraft': {'parentDraftId': None, 'groupNumber': None, 'requiredServices': [], 'proposal': None},
  'task.getDraftShareLink': {'state': 'NONE', 'path': None, 'expiresAt': None, 'opportunityState': 'OPEN'},
  'upload.listTaskDraftMedia': [],
  'customerAddress.taxResolutionForDraft': {'status': 'RESOLVED', 'reason': None, 'retryable': False, 'correction': 'NONE', 'suggestedAddress': None},
})
