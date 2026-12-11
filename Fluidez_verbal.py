#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on Fri Dec 11 10:47:39 2026
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
if getattr(sys, 'frozen', False):
    _thisDir = os.path.dirname(os.path.abspath(sys.executable))
else:
    _thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.5'
expName = 'Fluidez verbal'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1024,768]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = 'data/' + expInfo['participant'] + '_' + expName + '_' + expInfo['date']
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='/var/home/JustMarcos/Escritorio/Mis cosas/Uni/PsychoPy y experimentos/Fluidez verbal/Fluidez verbal.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=True,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='event'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='Pyglet',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='Pyglet'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "Inicio" ---
    text = visual.TextStim(win=win, name='text',
        text='¡Hola! Somos Alba, Mya y Marcos y te damos la bienvenida a nuestro experimento. Siga las instrucciones que te presentamos a continuación.\n\nEn pantalla aparecerá el nombre de una categoría y deberás escribir en 20 segundos todas las palabras que se te vengan a la mente sobre dicha categoría.\n\nPulsa espacio para continuar.\n',
        font='Arial',
        pos=[0,0], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "explicación" ---
    instrucciones = visual.TextStim(win=win, name='instrucciones',
        text='Antes de comenzar con el experimento comienza por hacer una prueba a continuación.\n\nPulsa espacio para continuar.',
        font='Arial',
        pos=[0,0], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "prueba_activa" ---
    categoria_ejemplo = visual.TextStim(win=win, name='categoria_ejemplo',
        text='Flores',
        font='Arial',
        pos=[0,0.3], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    practica_textbox1 = visual.TextBox2(
         win, text=None, placeholder='Escribe aquí...', font='Arial',
         ori=0.0, pos=[0,-0.3], draggable=False,      letterHeight=0.05,
         size=[0.5,0.5], borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=True,
         name='practica_textbox1',
         depth=-1, autoLog=True,
    )
    
    # --- Initialize components for Routine "comencemos" ---
    instrucciones1 = visual.TextStim(win=win, name='instrucciones1',
        text='¡Perfecto! Presta atención a la pantalla para saber cuándo cambia de categoría.\n\n¡Vamos allá!\n\nPulsa espacio para empezar el experimento.',
        font='Arial',
        pos=[0,0], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "pruebas_experimento" ---
    categoria_ejemplo1 = visual.TextStim(win=win, name='categoria_ejemplo1',
        text='',
        font='Arial',
        pos=[0,0.3], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    practica_textbox2 = visual.TextBox2(
         win, text=None, placeholder='Escribe aquí...', font='Arial',
         ori=0.0, pos=[0,-0.3], draggable=False,      letterHeight=0.05,
         size=[0.5,0.5], borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=True,
         name='practica_textbox2',
         depth=-1, autoLog=True,
    )
    
    # --- Initialize components for Routine "final" ---
    texto_final = visual.TextStim(win=win, name='texto_final',
        text='Muchas gracias por su participación.\n\nPulsa espacio para terminar.',
        font='Arial',
        pos=[0,0], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "Inicio" ---
    # create an object to store info about Routine Inicio
    Inicio = data.Routine(
        name='Inicio',
        components=[text],
    )
    Inicio.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from botón_arreglado
    event.clearEvents()
    # store start times for Inicio
    Inicio.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    Inicio.tStart = globalClock.getTime(format='float')
    Inicio.status = STARTED
    thisExp.addData('Inicio.started', Inicio.tStart)
    Inicio.maxDuration = None
    # keep track of which components have finished
    InicioComponents = Inicio.components
    for thisComponent in Inicio.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Inicio" ---
    thisExp.currentRoutine = Inicio
    Inicio.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text.started')
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from botón_arreglado
        keys = event.getKeys(keyList=['space'])
        if keys:
            thisExp.addData('key_resp.keys', keys[0])
            continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=Inicio,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            Inicio.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if Inicio.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in Inicio.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Inicio" ---
    for thisComponent in Inicio.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for Inicio
    Inicio.tStop = globalClock.getTime(format='float')
    Inicio.tStopRefresh = tThisFlipGlobal
    thisExp.addData('Inicio.stopped', Inicio.tStop)
    thisExp.nextEntry()
    # the Routine "Inicio" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "explicación" ---
    # create an object to store info about Routine explicación
    explicación = data.Routine(
        name='explicación',
        components=[instrucciones],
    )
    explicación.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from botón_arreglado1
    event.clearEvents()
    # store start times for explicación
    explicación.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    explicación.tStart = globalClock.getTime(format='float')
    explicación.status = STARTED
    thisExp.addData('explicación.started', explicación.tStart)
    explicación.maxDuration = None
    # keep track of which components have finished
    explicaciónComponents = explicación.components
    for thisComponent in explicación.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "explicación" ---
    thisExp.currentRoutine = explicación
    explicación.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instrucciones* updates
        
        # if instrucciones is starting this frame...
        if instrucciones.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            instrucciones.frameNStart = frameN  # exact frame index
            instrucciones.tStart = t  # local t and not account for scr refresh
            instrucciones.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instrucciones, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instrucciones.started')
            # update status
            instrucciones.status = STARTED
            instrucciones.setAutoDraw(True)
        
        # if instrucciones is active this frame...
        if instrucciones.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from botón_arreglado1
        keys = event.getKeys(keyList=['y', 'n', 'left', 'right', 'space'])
        if keys:
            thisExp.addData('key_resp.keys', keys[0])
            continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=explicación,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            explicación.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if explicación.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in explicación.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "explicación" ---
    for thisComponent in explicación.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for explicación
    explicación.tStop = globalClock.getTime(format='float')
    explicación.tStopRefresh = tThisFlipGlobal
    thisExp.addData('explicación.stopped', explicación.tStop)
    thisExp.nextEntry()
    # the Routine "explicación" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "prueba_activa" ---
    # create an object to store info about Routine prueba_activa
    prueba_activa = data.Routine(
        name='prueba_activa',
        components=[categoria_ejemplo, practica_textbox1],
    )
    prueba_activa.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    practica_textbox1.reset()
    # store start times for prueba_activa
    prueba_activa.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prueba_activa.tStart = globalClock.getTime(format='float')
    prueba_activa.status = STARTED
    thisExp.addData('prueba_activa.started', prueba_activa.tStart)
    prueba_activa.maxDuration = None
    # keep track of which components have finished
    prueba_activaComponents = prueba_activa.components
    for thisComponent in prueba_activa.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "prueba_activa" ---
    thisExp.currentRoutine = prueba_activa
    prueba_activa.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 20.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *categoria_ejemplo* updates
        
        # if categoria_ejemplo is starting this frame...
        if categoria_ejemplo.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            categoria_ejemplo.frameNStart = frameN  # exact frame index
            categoria_ejemplo.tStart = t  # local t and not account for scr refresh
            categoria_ejemplo.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(categoria_ejemplo, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'categoria_ejemplo.started')
            # update status
            categoria_ejemplo.status = STARTED
            categoria_ejemplo.setAutoDraw(True)
        
        # if categoria_ejemplo is active this frame...
        if categoria_ejemplo.status == STARTED:
            # update params
            pass
        
        # if categoria_ejemplo is stopping this frame...
        if categoria_ejemplo.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > categoria_ejemplo.tStartRefresh + 20-frameTolerance:
                # keep track of stop time/frame for later
                categoria_ejemplo.tStop = t  # not accounting for scr refresh
                categoria_ejemplo.tStopRefresh = tThisFlipGlobal  # on global time
                categoria_ejemplo.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'categoria_ejemplo.stopped')
                # update status
                categoria_ejemplo.status = FINISHED
                categoria_ejemplo.setAutoDraw(False)
        
        # *practica_textbox1* updates
        
        # if practica_textbox1 is starting this frame...
        if practica_textbox1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            practica_textbox1.frameNStart = frameN  # exact frame index
            practica_textbox1.tStart = t  # local t and not account for scr refresh
            practica_textbox1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(practica_textbox1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'practica_textbox1.started')
            # update status
            practica_textbox1.status = STARTED
            practica_textbox1.setAutoDraw(True)
        
        # if practica_textbox1 is active this frame...
        if practica_textbox1.status == STARTED:
            # update params
            pass
        
        # if practica_textbox1 is stopping this frame...
        if practica_textbox1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > practica_textbox1.tStartRefresh + 20-frameTolerance:
                # keep track of stop time/frame for later
                practica_textbox1.tStop = t  # not accounting for scr refresh
                practica_textbox1.tStopRefresh = tThisFlipGlobal  # on global time
                practica_textbox1.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practica_textbox1.stopped')
                # update status
                practica_textbox1.status = FINISHED
                practica_textbox1.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=prueba_activa,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prueba_activa.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prueba_activa.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prueba_activa.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prueba_activa" ---
    for thisComponent in prueba_activa.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prueba_activa
    prueba_activa.tStop = globalClock.getTime(format='float')
    prueba_activa.tStopRefresh = tThisFlipGlobal
    thisExp.addData('prueba_activa.stopped', prueba_activa.tStop)
    thisExp.addData('practica_textbox1.text',practica_textbox1.text)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if prueba_activa.maxDurationReached:
        routineTimer.addTime(-prueba_activa.maxDuration)
    elif prueba_activa.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-20.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "comencemos" ---
    # create an object to store info about Routine comencemos
    comencemos = data.Routine(
        name='comencemos',
        components=[instrucciones1],
    )
    comencemos.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from botón_arreglado2
    event.clearEvents()
    # store start times for comencemos
    comencemos.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    comencemos.tStart = globalClock.getTime(format='float')
    comencemos.status = STARTED
    thisExp.addData('comencemos.started', comencemos.tStart)
    comencemos.maxDuration = None
    # keep track of which components have finished
    comencemosComponents = comencemos.components
    for thisComponent in comencemos.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "comencemos" ---
    thisExp.currentRoutine = comencemos
    comencemos.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instrucciones1* updates
        
        # if instrucciones1 is starting this frame...
        if instrucciones1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            instrucciones1.frameNStart = frameN  # exact frame index
            instrucciones1.tStart = t  # local t and not account for scr refresh
            instrucciones1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instrucciones1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instrucciones1.started')
            # update status
            instrucciones1.status = STARTED
            instrucciones1.setAutoDraw(True)
        
        # if instrucciones1 is active this frame...
        if instrucciones1.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from botón_arreglado2
        keys = event.getKeys(keyList=['y', 'n', 'left', 'right', 'space'])
        if keys:
            thisExp.addData('key_resp.keys', keys[0])
            continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=comencemos,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            comencemos.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if comencemos.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in comencemos.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "comencemos" ---
    for thisComponent in comencemos.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for comencemos
    comencemos.tStop = globalClock.getTime(format='float')
    comencemos.tStopRefresh = tThisFlipGlobal
    thisExp.addData('comencemos.stopped', comencemos.tStop)
    thisExp.nextEntry()
    # the Routine "comencemos" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler2(
        name='trials',
        nReps=1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('categorias.xlsx'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial in trials:
        trials.status = STARTED
        if hasattr(thisTrial, 'status'):
            thisTrial.status = STARTED
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "pruebas_experimento" ---
        # create an object to store info about Routine pruebas_experimento
        pruebas_experimento = data.Routine(
            name='pruebas_experimento',
            components=[categoria_ejemplo1, practica_textbox2],
        )
        pruebas_experimento.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        categoria_ejemplo1.setText(categorias)
        practica_textbox2.reset()
        # store start times for pruebas_experimento
        pruebas_experimento.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        pruebas_experimento.tStart = globalClock.getTime(format='float')
        pruebas_experimento.status = STARTED
        thisExp.addData('pruebas_experimento.started', pruebas_experimento.tStart)
        pruebas_experimento.maxDuration = None
        # keep track of which components have finished
        pruebas_experimentoComponents = pruebas_experimento.components
        for thisComponent in pruebas_experimento.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "pruebas_experimento" ---
        thisExp.currentRoutine = pruebas_experimento
        pruebas_experimento.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 20.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *categoria_ejemplo1* updates
            
            # if categoria_ejemplo1 is starting this frame...
            if categoria_ejemplo1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                categoria_ejemplo1.frameNStart = frameN  # exact frame index
                categoria_ejemplo1.tStart = t  # local t and not account for scr refresh
                categoria_ejemplo1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(categoria_ejemplo1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'categoria_ejemplo1.started')
                # update status
                categoria_ejemplo1.status = STARTED
                categoria_ejemplo1.setAutoDraw(True)
            
            # if categoria_ejemplo1 is active this frame...
            if categoria_ejemplo1.status == STARTED:
                # update params
                pass
            
            # if categoria_ejemplo1 is stopping this frame...
            if categoria_ejemplo1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > categoria_ejemplo1.tStartRefresh + 20-frameTolerance:
                    # keep track of stop time/frame for later
                    categoria_ejemplo1.tStop = t  # not accounting for scr refresh
                    categoria_ejemplo1.tStopRefresh = tThisFlipGlobal  # on global time
                    categoria_ejemplo1.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'categoria_ejemplo1.stopped')
                    # update status
                    categoria_ejemplo1.status = FINISHED
                    categoria_ejemplo1.setAutoDraw(False)
            
            # *practica_textbox2* updates
            
            # if practica_textbox2 is starting this frame...
            if practica_textbox2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                practica_textbox2.frameNStart = frameN  # exact frame index
                practica_textbox2.tStart = t  # local t and not account for scr refresh
                practica_textbox2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(practica_textbox2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'practica_textbox2.started')
                # update status
                practica_textbox2.status = STARTED
                practica_textbox2.setAutoDraw(True)
            
            # if practica_textbox2 is active this frame...
            if practica_textbox2.status == STARTED:
                # update params
                pass
            
            # if practica_textbox2 is stopping this frame...
            if practica_textbox2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > practica_textbox2.tStartRefresh + 20-frameTolerance:
                    # keep track of stop time/frame for later
                    practica_textbox2.tStop = t  # not accounting for scr refresh
                    practica_textbox2.tStopRefresh = tThisFlipGlobal  # on global time
                    practica_textbox2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'practica_textbox2.stopped')
                    # update status
                    practica_textbox2.status = FINISHED
                    practica_textbox2.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=pruebas_experimento,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                pruebas_experimento.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if pruebas_experimento.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in pruebas_experimento.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pruebas_experimento" ---
        for thisComponent in pruebas_experimento.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for pruebas_experimento
        pruebas_experimento.tStop = globalClock.getTime(format='float')
        pruebas_experimento.tStopRefresh = tThisFlipGlobal
        thisExp.addData('pruebas_experimento.stopped', pruebas_experimento.tStop)
        trials.addData('practica_textbox2.text',practica_textbox2.text)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if pruebas_experimento.maxDurationReached:
            routineTimer.addTime(-pruebas_experimento.maxDuration)
        elif pruebas_experimento.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-20.000000)
        # mark thisTrial as finished
        if hasattr(thisTrial, 'status'):
            thisTrial.status = FINISHED
        # if awaiting a pause, pause now
        if trials.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials.status = STARTED
        thisExp.nextEntry()
        
    # completed 1 repeats of 'trials'
    trials.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "final" ---
    # create an object to store info about Routine final
    final = data.Routine(
        name='final',
        components=[texto_final],
    )
    final.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from botón_arreglado3
    event.clearEvents()
    # store start times for final
    final.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    final.tStart = globalClock.getTime(format='float')
    final.status = STARTED
    thisExp.addData('final.started', final.tStart)
    final.maxDuration = None
    # keep track of which components have finished
    finalComponents = final.components
    for thisComponent in final.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "final" ---
    thisExp.currentRoutine = final
    final.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *texto_final* updates
        
        # if texto_final is starting this frame...
        if texto_final.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            texto_final.frameNStart = frameN  # exact frame index
            texto_final.tStart = t  # local t and not account for scr refresh
            texto_final.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(texto_final, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'texto_final.started')
            # update status
            texto_final.status = STARTED
            texto_final.setAutoDraw(True)
        
        # if texto_final is active this frame...
        if texto_final.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from botón_arreglado3
        keys = event.getKeys(keyList=['y', 'n', 'left', 'right', 'space'])
        if keys:
            thisExp.addData('key_resp.keys', keys[0])
            continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=final,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            final.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if final.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in final.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "final" ---
    for thisComponent in final.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for final
    final.tStop = globalClock.getTime(format='float')
    final.tStopRefresh = tThisFlipGlobal
    thisExp.addData('final.stopped', final.tStop)
    thisExp.nextEntry()
    # the Routine "final" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
