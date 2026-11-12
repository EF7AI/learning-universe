export const htmlPracticeByLesson: Readonly<Record<string, string>> = {
 'html-document': 'html-task-document',
 'html-text': 'html-task-article',
 'html-paths': 'html-task-paths',
 'html-tables': 'html-task-table',
 'html-forms': 'html-task-form',
 'html-form-choices': 'html-task-form-choices',
};

export function restoreHtmlBookmark(parts: string[]) {
 if (parts[0] !== 'html') return parts[2] || null;
 if (parts[1] === 'lessons' && parts[2] === 'html-links') {
  const url = new URL(location.href);
  const screen = url.searchParams.get('screen');
  if (screen?.startsWith('html-links:')) url.searchParams.set('screen', screen.replace('html-links:', 'html-text:'));
  url.hash = '/html/lessons/html-text';
  history.replaceState(history.state, '', url);
  return 'html-text';
 }
 if (parts[1] === 'tasks' && parts[2] === 'html-task-navigation') return 'html-task-article';
 return parts[2] || null;
}
