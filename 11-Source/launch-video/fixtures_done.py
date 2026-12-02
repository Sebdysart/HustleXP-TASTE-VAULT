from fixtures import FIX as BASE_FIX, TASKS_FIX
FIX = dict(BASE_FIX); FIX.update(TASKS_FIX)
FIX.update({
  'task.getSchedule': {'currentDate': '2026-12-05', 'history': [], 'canPropose': False, 'canRespond': False, 'canOverride': False},
  'task.getProof': {'id': 'film-proof-1', 'description': None,
                    'photos': [{'id': 'film-photo-1', 'content_type': 'image/webp', 'sequence_number': 1,
                                'download_url': 'https://app.local/film/proof-gutters.webp', 'delivery_status': 'READY'}],
                    'videos': []},
  'completionVerification.revealForPoster': {'taskId': 'film-task-1', 'status': 'ACTIVE', 'code': '482913',
                                             'expiresAt': '2026-12-05T20:00:00.000Z', 'reused': False},
})
