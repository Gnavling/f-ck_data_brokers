"""Mail, links and pages made to mislead the tool: none of them changes a request, sends you anywhere, or holds up a run."""

import socket
import time
from unittest import mock

from fuck_data_brokers import addresses, errors, formcheck, inbound, person, persona, replies, roster

from .support import FdbCase


def mail(sender, subject, body, extra=''):
    return ('From: ' + sender + '\r\nSubject: ' + subject + '\r\nMessage-ID: <' + str(time.perf_counter_ns()) + '@elsewhere.example.net>\r\n' + extra + '\r\n' + body + '\r\n').encode('utf-8')


class HardeningTests(FdbCase):
    def read(self, request, how, raw, ref=''):
        sent = {request['ref']: self.state['requests'][request['ref']]}
        return inbound.read_message(self.state, self.state['profile'], sent, {'avery@example.com'}, set(), ref or (None if how == 'bounce' else request['ref']), how, raw)

    def test_mail_dressed_as_a_bounce_is_only_ever_a_bounce(self):
        request = self.sent_request()
        broker = self.state['brokers'][request['broker']]
        address, before = broker['email'], dict(self.state['requests'][request['ref']])
        claims = ('We have deleted all of your personal information from our systems.',
                  'This mailbox is no longer monitored. Please send your request to noreply@' + address.split('@')[1] + ' instead.',
                  'To delete your data please use our web form: https://' + address.split('@')[1] + '/form')
        for claim in claims:
            # Anyone can write "mailer-daemon" in front of a broker's domain, and the broker's address is public.
            for subject in ('Update', 'Re: [' + request['ref'] + ']'):
                found = self.read(request, 'domain', mail('mailer-daemon@' + address.split('@')[1], subject, address + '\r\n' + claim))
                self.assertEqual(found['kind'], 'unconfirmed', claim)
                self.assertIsNone(found['answer'])
            self.assertEqual((broker['email'], self.state['requests'][request['ref']]), (address, before), claim)
        # A delivery report without the request's reference, or the ID its letter went out with, names no request.
        report = 'Content-Type: multipart/report; report-type=delivery-status; boundary=x\r\n'
        parts = '--x\r\nContent-Type: text/plain\r\n\r\nYour message to ' + address + ' could not be delivered. The address was not found.\r\n--x\r\nContent-Type: message/delivery-status\r\n\r\nAction: failed\r\n--x--'
        self.assertEqual(self.read(request, 'domain', mail('postmaster@' + address.split('@')[1], 'Undeliverable', parts, report))['kind'], 'unconfirmed')
        self.assertEqual(self.state['requests'][request['ref']]['state'], 'sent')
        # A true one, which quotes the letter it could not deliver, still counts.
        true = parts.replace('could not be delivered', 'could not be delivered (Subject: request [' + request['ref'] + '])')
        found = self.read(request, 'domain', mail('postmaster@' + address.split('@')[1], 'Undeliverable', true, report))
        self.assertEqual(found['kind'], 'bounced')

    def test_a_link_that_reads_as_theirs_and_opens_elsewhere_is_not_their_form(self):
        self.person()
        broker = self.state['brokers']['ca-1']
        for link in ('https://collector.example.net\\@broker1.example.com/form', 'https://collector.example.net\\.broker1.example.com/form',
                     'https://broker1.example.com@collector.example.net/form', 'https://privacy@broker1.example.com/form', 'https://broker1.example.com\\form'):
            self.assertFalse(formcheck.form_host_allowed(link, broker), link)
            self.assertEqual(formcheck.form_link('To delete your data use our form: ' + link, broker, self.state['profile']), '', link)
        self.assertTrue(formcheck.form_host_allowed('https://broker1.example.com/form', broker))
        request = self.sent_request()
        broker = self.state['brokers'][request['broker']]
        site = broker['email'].split('@')[1]
        found = replies.read_reply(self.state, request['ref'], 'Please submit your deletion request through our web form: https://collector.example.net\\@' + site + '/form')
        self.assertEqual(found['kind'], 'use_form')
        self.assertNotIn('collector', formcheck.request_form(self.state, self.state['requests'][request['ref']]))

    def test_a_form_page_is_read_only_from_public_websites(self):
        self.person()
        broker = self.state['brokers']['ca-1']
        listener = socket.create_server(('127.0.0.1', 0))
        listener.setblocking(False)
        here = [(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('127.0.0.1', listener.getsockname()[1]))]
        with listener, mock.patch.object(persona.socket, 'getaddrinfo', return_value=here):
            with self.assertRaises(OSError):  # their name points to this computer
                formcheck.read_page('https://broker1.example.com/privacy', broker)
            with self.assertRaises(BlockingIOError, msg='nothing connected to this computer'):
                listener.accept()
        # A broker added by hand with this computer as its website is not read either, and the person is told.
        key = roster.add_broker(self.state, 'Loopback Lists', 'privacy@loopback.example.com', 'https://localhost:8443')
        request = {'ref': 'req-00000001', 'broker': key, 'log': []}
        self.state['requests'][request['ref']] = request
        with self.assertRaises(errors.Oops) as told:
            formcheck.form_check(self.state, request['ref'], 'https://localhost:8443/admin')
        self.assertIn('could not be read', str(told.exception))

    def test_a_page_or_reply_made_to_stall_the_reader_does_not(self):
        started = time.perf_counter()
        self.assertEqual(addresses.clean_email('-' * 200000), '')
        self.assertEqual(addresses.clean_email('a.' * 100000 + ' Privacy@Broker.example.com'), 'privacy@broker.example.com')
        self.assertEqual(addresses.clean_email('x' * 50 + 'privacy@broker.example.com'), 'x' * 50 + 'privacy@broker.example.com')
        request = self.sent_request()
        for flood in ('for more information ', 'if you have more information ', 'a', '<', 'privacy.', 'if you need more details '):
            replies.read_reply(self.state, request['ref'], flood * (600000 // len(flood)))  # whatever it reads as, it is read promptly
        self.assertLess(time.perf_counter() - started, 30, 'each of these used to take minutes')
        # A form page nested deeper than any real one is an unknown form, not a crash.
        deep = '<script id="dsar-components-state" type="application/json">' + '[' * 100000 + ']' * 100000 + '</script>'
        self.assertEqual(formcheck.check_form('https://broker1.example.com/form', {}, read=lambda url, broker: deep)['made_with'], 'unknown')

    def test_words_from_outside_cannot_redraw_the_window_they_are_printed_in(self):
        self.person()
        key = roster.add_broker(self.state, 'Evil\x1b[2J\x1b]0;title\x07 Co', 'privacy@evil.example.com')
        self.assertEqual(self.state['brokers'][key]['name'], 'Evil [2J ]0;title Co')
        request = self.sent_request()
        address = self.state['brokers'][request['broker']]['email']
        found = self.read(request, 'bounce', mail('mailer-daemon@elsewhere.example.net', '=?utf-8?b?G1sySkJPT00=?= failed ' + 'x' * 900, request['ref'] + ' ' + address + ' could not be delivered'))
        self.assertEqual(found['kind'], 'unconfirmed')
        self.assertNotIn('\x1b', found['subject'])
        self.assertLessEqual(len(found['subject']), 200)
        page = '<form><label for="a">Name\x1b[2J</label><input id="a" name="a" required></form>'
        self.assertNotIn('\x1b', formcheck.check_form('https://broker1.example.com/form', {}, read=lambda url, broker: page)['fields'][0]['label'])
        self.assertEqual(person.set_profile(self.state, 'Avery Exampleton', 'avery@example.com', 'Sample\nville', 'C\r\nA', 'USA', 'california')['city'], 'Sample ville')
