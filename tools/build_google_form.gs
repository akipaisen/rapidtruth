/**
 * RapidTruth — User Study Google Form builder
 * ------------------------------------------------------------
 * HOW TO RUN (one time, ~1 minute):
 *  1. Go to  https://script.google.com  and click  "New project".
 *  2. Delete the sample code, paste ALL of this file in.
 *  3. Click  Run  (the ▶ button).  Select  buildRapidTruthForm.
 *  4. First run asks for authorization -> allow it (it's your own account).
 *  5. Open  View -> Logs  (or Execution log). It prints TWO links:
 *        EDIT   link  -> to tweak the form
 *        SHARE  link  -> the one you send to participants
 *  6. Responses auto-collect. In the form, click  Responses -> the green
 *     Sheets icon to get a spreadsheet you can export and send me to tally.
 * ------------------------------------------------------------
 */
function buildRapidTruthForm() {
  var SCALE = ['Strongly Disagree', 'Disagree', 'Neutral', 'Agree', 'Strongly Agree'];
  var MESSAGES = ['Message 1', 'Message 2', 'Message 3', 'Message 4', 'Message 5', 'Message 6'];

  var form = FormApp.create('RapidTruth — User Study')
    .setDescription(
      'Thank you for helping test RapidTruth, a WhatsApp bot that checks whether health ' +
      'messages are true or false. You will receive 6 health messages, decide for yourself ' +
      'first, then check each with the bot. There are no right or wrong answers — we want ' +
      'your honest opinion. Responses are anonymous and used only for this student project.')
    .setCollectEmail(false)
    .setProgressBar(true);

  // ---------- Part 1: About you ----------
  form.addSectionHeaderItem().setTitle('Part 1 — About you');

  form.addTextItem().setTitle('Participant ID (facilitator fills)').setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle('Group (facilitator fills)')
    .setChoiceValues(['A (Model M1)', 'B (Model M3)'])
    .setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle('Age range')
    .setChoiceValues(['18–24', '25–34', '35–44', '45+'])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Which language do you mostly use on WhatsApp?')
    .setChoiceValues(['Malay', 'English', 'Both'])
    .setRequired(true);

  // ---------- Part 2: The test (behavioural) ----------
  form.addSectionHeaderItem()
    .setTitle('Part 2 — The test')
    .setHelpText('For each message: first decide yourself, then forward it to the bot and record what it said.');

  form.addGridItem()
    .setTitle('(a) Your OWN guess BEFORE using the bot')
    .setRows(MESSAGES)
    .setColumns(['True', 'False', 'Not sure'])
    .setRequired(true);

  form.addGridItem()
    .setTitle('(b) What the BOT said')
    .setRows(MESSAGES)
    .setColumns(['Real', 'Fake', 'Uncertain'])
    .setRequired(true);

  form.addGridItem()
    .setTitle('(c) Would you SHARE the message after checking?')
    .setRows(MESSAGES)
    .setColumns(['Yes', 'No'])
    .setRequired(true);

  // ---------- Part 3: Rate the bot (Likert) ----------
  form.addSectionHeaderItem()
    .setTitle('Part 3 — Rate the bot')
    .setHelpText('1 = Strongly Disagree … 5 = Strongly Agree');

  form.addGridItem().setTitle('Accuracy')
    .setRows([
      'The bot’s verdicts matched what was actually true or false.',
      'The Truth Score reflected how true/false each claim really was.'])
    .setColumns(SCALE).setRequired(true);

  form.addGridItem().setTitle('Trust')
    .setRows([
      'I would trust this bot before sharing a health message.',
      'I would recommend this bot to my family or friends.'])
    .setColumns(SCALE).setRequired(true);

  form.addGridItem().setTitle('Evidence')
    .setRows([
      'The evidence / explanation the bot gave was helpful.',
      'The evidence was relevant to the message I sent.'])
    .setColumns(SCALE).setRequired(true);

  form.addGridItem().setTitle('Ease of use')
    .setRows([
      'It was easy to send a message and get a result.',
      'The bot’s reply was easy to understand.'])
    .setColumns(SCALE).setRequired(true);

  form.addGridItem().setTitle('Layout & speed (UI / UX)')
    .setRows([
      'The reply was well laid out and clear to read.',
      'The bot responded quickly enough.'])
    .setColumns(SCALE).setRequired(true);

  form.addScaleItem().setTitle('Overall, I am satisfied with this fact-checking bot.')
    .setBounds(1, 5)
    .setLabels('Strongly Disagree', 'Strongly Agree')
    .setRequired(true);

  // ---------- Part 4: Feedback ----------
  form.addSectionHeaderItem().setTitle('Part 4 — Your feedback');
  form.addParagraphTextItem().setTitle('What did you like most about the bot?');
  form.addParagraphTextItem().setTitle('What was confusing or could be improved?');
  form.addParagraphTextItem().setTitle('Did the bot change your mind about any message? Which one, and why?');

  // ---------- Output the links ----------
  Logger.log('==============================================');
  Logger.log('EDIT  (you): ' + form.getEditUrl());
  Logger.log('SHARE (send to participants): ' + form.getPublishedUrl());
  Logger.log('==============================================');
}
