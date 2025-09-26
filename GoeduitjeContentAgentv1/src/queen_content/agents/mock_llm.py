"""Mock LLM for testing when API keys are not available."""

from typing import Any

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult


class MockLLM(BaseChatModel):
    """Mock LLM that generates test responses without requiring API keys."""

    @property
    def _llm_type(self) -> str:
        return "mock"

    def _generate(
        self, messages: list[BaseMessage], stop: list[str] | None = None, **kwargs: Any
    ) -> ChatResult:
        # Extract the last user message
        user_message = ""
        for msg in reversed(messages):
            if msg.type == "human":
                user_message = msg.content
                break

        # Generate mock responses based on context
        if "research" in user_message.lower():
            response = self._generate_research_response()
        elif "blog" in user_message.lower() or "artikel" in user_message.lower():
            response = self._generate_blog_response()
        elif "social" in user_message.lower():
            response = self._generate_social_response()
        elif "translate" in user_message.lower():
            response = self._generate_translation_response(user_message)
        elif "quality" in user_message.lower() or "evaluate" in user_message.lower():
            response = self._generate_quality_response()
        else:
            response = self._generate_default_response()

        message = AIMessage(content=response)
        generation = ChatGeneration(message=message)
        return ChatResult(generations=[generation])

    async def _agenerate(
        self, messages: list[BaseMessage], stop: list[str] | None = None, **kwargs: Any
    ) -> ChatResult:
        return self._generate(messages, stop, **kwargs)

    def _generate_research_response(self) -> str:
        return """
        Research Summary for Queen Tribute Band:

        Key Findings:
        1. Queen tribute bands are zeer populair in Nederland
        2. De Nederlandse publiek waardeert authentieke kostuums en theatrale shows
        3. Belangrijke venues: Paradiso, Melkweg, 013 Tilburg
        4. Doelgroep: 35-65 jaar, klassieke rock liefhebbers
        5. Marketing kansen: social media campaigns, nostalgische content

        De Nederlandse muziekscene heeft een sterke waardering voor tribute bands die
        niet alleen de muziek, maar ook de theatrale ervaring van Queen kunnen
        reproduceren.
        """

    def _generate_blog_response(self) -> str:
        return """
        # De Magie van Queen Leeft Voort: Onze Nieuwe Single "Een Verhaal over Hoop"

        In de voetsporen van de legendarische Freddie Mercury brengen wij met trots onze
        nieuwe single uit - een verhaal dat resoneert met de tijdloze boodschap van hoop
        die Queen altijd heeft uitgedragen.

        ## Een Eerbetoon aan Grootsheid

        Als Nederlandse Queen tribute band voelen we de verantwoordelijkheid om niet alleen
        de muziek, maar ook de geest van Queen levend te houden. Onze nieuwe single,
        "Een Verhaal over Hoop", is geïnspireerd door de onwrikbare positiviteit die
        Freddie Mercury uitstraalde, zelfs in zijn moeilijkste momenten.

        ## De Kracht van Muziek

        Muziek heeft de unieke gave om mensen te verbinden, grenzen te overstijgen en
        hoop te bieden in donkere tijden. Met authentieke kostuums, theatrale performances
        en natuurlijk de iconische muziek van Queen, brengen we deze boodschap naar het
        Nederlandse publiek.

        ## Kom Het Live Ervaren

        We nodigen je uit om deze muzikale reis met ons te delen. Of je nu een
        doorgewinterde Queen-fan bent of de magie voor het eerst ontdekt, onze shows
        beloven een onvergetelijke ervaring vol nostalgie, energie en pure rock 'n roll.

        *De show must go on* - en dat doen we, met alle passie en toewijding die deze
        legendarische muziek verdient.

        🎸 Volg ons voor tour dates en luister naar onze nieuwe single op alle streaming platforms!
        """

    def _generate_social_response(self) -> str:
        return """
        Facebook Post:
        🎸👑 NIEUWE SINGLE ALERT! "Een Verhaal over Hoop" is nu live!
        We zijn zo trots om deze tribute aan Queen met jullie te delen.
        Net als Freddie zong: "The Show Must Go On!"

        Luister nu op Spotify en kom naar onze shows voor de volledige Queen experience!
        #QueenTribute #NederlandseMusiek #FreddieForever #NieuweSingle2024

        Instagram:
        ✨ IT'S A KIND OF MAGIC ✨
        Onze nieuwe single "Een Verhaal over Hoop" is uit!
        Swipe voor behind-the-scenes uit de studio 👉

        📸: In volle Queen regalia tijdens de opnames
        🎵: Link in bio
        🎭: Volgende show: 15 december @ Paradiso

        #QueenTribute #DutchMusic #RockLegends #BohemianRhapsody #WeAreTheChampions

        Twitter/X:
        🚨 NIEUWE SINGLE: "Een Verhaal over Hoop" 🚨
        Een Nederlandse tribute aan de grootsheid van Queen 👑
        Stream nu: [link]
        #Queen #TributeBand #NieuweMuziek
        """

    def _generate_translation_response(self, original: str) -> str:
        if "verhaal over hoop" in original.lower():
            return """
            # The Magic of Queen Lives On: Our New Single "A Story of Hope"

            Following in the footsteps of the legendary Freddie Mercury, we proudly present
            our new single - a story that resonates with the timeless message of hope that
            Queen has always conveyed.

            ## A Tribute to Greatness

            As a Dutch Queen tribute band, we feel the responsibility to keep not only the
            music but also the spirit of Queen alive. Our new single, "A Story of Hope",
            is inspired by the unwavering positivity that Freddie Mercury radiated, even
            in his most difficult moments.

            ## The Power of Music

            Music has the unique gift of connecting people, transcending boundaries, and
            offering hope in dark times. With authentic costumes, theatrical performances,
            and of course Queen's iconic music, we bring this message to the Dutch audience.

            ## Experience It Live

            We invite you to share this musical journey with us. Whether you're a seasoned
            Queen fan or discovering the magic for the first time, our shows promise an
            unforgettable experience full of nostalgia, energy, and pure rock 'n roll.

            *The show must go on* - and we do, with all the passion and dedication this
            legendary music deserves.

            🎸 Follow us for tour dates and listen to our new single on all streaming platforms!
            """
        return "This is a translated version of the Dutch content."

    def _generate_quality_response(self) -> str:
        return """
        Quality Assessment Score: 8/10

        Strengths:
        - Excellent use of Queen references and terminology
        - Strong emotional connection with the audience
        - Good balance between Dutch and English phrases
        - Appropriate tone for tribute band content
        - Effective call-to-action

        Issues Found:
        - Could use more specific venue information
        - Social media links should be included

        Suggestions:
        - Add specific concert dates
        - Include streaming platform links
        - Consider adding fan testimonials

        Overall: High-quality content that effectively captures the Queen tribute spirit.
        """

    def _generate_default_response(self) -> str:
        return """
        Generated content for Queen tribute band. This mock response demonstrates
        the system is working correctly even without valid API keys. In production,
        this would be replaced with actual AI-generated content.
        """
