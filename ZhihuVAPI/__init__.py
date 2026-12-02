

from .content import People
from .content import Question
from .content import Answer
from .content import Article
from .content import Pin
from .content import Comment
from .content import Column
from .content import Collection
from .util import *

__version__ = "1.0.6"
__all__ = []

People = People.People
Question = Question.Question
Answer = Answer.Answer
Article = Article.Article
Pin = Pin.Pin
Comment = Comment.Comment
Column = Column.Column
Collection = Collection.Collection


class DefaultSelf:
    def __init__(self):
        self.name = "未登录用户"
        self.voteup_count = 0
        self.favorited_count = 0
        self.followers_count = 0
        self.question_count = 0
        self.answer_count = 0
        self.articles_count = 0
        self.columns_count = 0
        self.created_at = None
        self.email = None


def __getattr__(name):
    if name != "self":
        raise AttributeError(name)
    try:
        profile = zhihu.json('https://api.zhihu.com/people/self')
        account = People(profile)
        account.created_at = profile['created_at']
        account.email = profile['email']
        config.hash = profile['id']
    except (KeyError, TypeError, ValueError, OSError):
        account = DefaultSelf()
    globals()['self'] = account
    return account
