import logging
import os

from dotenv import load_dotenv
from telegram import Update, ForceReply
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext


with open('quiz-questions/1vs1200.txt', 'r', encoding='KOI8-R') as f:
    file_contents = f.read()

questions_descriptions = file_contents.split('\n\n')
questions = []
answers = []
for part in questions_descriptions:
    if 'Вопрос' in part:
        questions.append(part.split(':\n')[1].replace('\n', ' '))
    if 'Ответ' in part:
        answers.append(part.split(':\n')[1].replace('\n', ' '))
questions_and_answers = dict(zip(questions, answers))


def start(engine: Update, context: CallbackContext) -> None:
    user = engine.effective_user
    engine.message.reply_markdown_v2(
        fr'Здравствуйте, {user.mention_markdown_v2()}\!',
        reply_markup=ForceReply(selective=True),
    )


def help_command(engine: Update, context: CallbackContext) -> None:
    engine.message.reply_text('Помощь!')


def echo(engine: Update, context: CallbackContext) -> None:
    engine.message.reply_text(engine.message.text)


def main() -> None:
    load_dotenv()
    logging.basicConfig(
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
    )
    logger = logging.getLogger(__name__)
    tg_token = os.environ['TG_TOKEN']
    engine = Updater(tg_token)

    dispatcher = engine.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("help", help_command))

    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))

    engine.start_polling()
    engine.idle()


if __name__ == '__main__':
    main()